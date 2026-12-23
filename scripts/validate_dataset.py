#!/usr/bin/env python3
"""Deterministic schema, UTF-8, script, and JSON/CSV parity validator.

Validates:
1. data/first_100_concepts_15_languages.csv & .json
   - Valid UTF-8 (no replacement or control characters)
   - Exactly 100 unique concept IDs across 10 expected categories
   - 15 non-empty language columns + 5 non-empty romanization columns per concept
   - Expected script presence for zh (Han), ja (Kana), ko (Hangul), hi (Devanagari), ar (Arabic)
   - Exact cell-for-cell parity between CSV and JSON
2. data/toddler_mispronunciation_patterns.csv & .json
   - Valid UTF-8, >= 45 unique pattern IDs, zero empty cells
   - All 5 core pattern types present (metathesis, cluster_reduction, reduplication,
     consonant_harmony, folk_etymology)
   - Exact cell-for-cell parity between CSV and JSON
3. Repository metadata files (LICENSE, CITATION.cff, README.md)
"""

from __future__ import annotations

import csv
import json
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

EXPECTED_LANGUAGES = [
    "en",
    "es",
    "fr",
    "de",
    "pt",
    "it",
    "zh",
    "ja",
    "ko",
    "hi",
    "tl",
    "vi",
    "ar",
    "sw",
    "nl",
]

ROMANIZATION_MAP = {
    "zh": "zh_pinyin",
    "ja": "ja_romaji",
    "ko": "ko_romanization",
    "hi": "hi_romanization",
    "ar": "ar_romanization",
}

EXPECTED_CONCEPT_COLUMNS = [
    "concept_id",
    "category",
    "concept_gloss",
    "en",
    "es",
    "fr",
    "de",
    "pt",
    "it",
    "zh",
    "zh_pinyin",
    "ja",
    "ja_romaji",
    "ko",
    "ko_romanization",
    "hi",
    "hi_romanization",
    "tl",
    "vi",
    "ar",
    "ar_romanization",
    "sw",
    "nl",
]

EXPECTED_CATEGORIES = {
    "People",
    "Food & Drink",
    "Animals",
    "Nature",
    "Daily Routines",
    "Action Words",
    "Social/Polite",
    "Body",
    "Objects",
    "Feelings",
}

EXPECTED_PATTERN_COLUMNS = [
    "pattern_id",
    "language",
    "language_name",
    "target_word",
    "target_gloss",
    "toddler_pronunciation",
    "pattern_type",
    "phonological_note",
    "age_era_note",
]

CORE_PATTERN_TYPES = {
    "metathesis",
    "cluster_reduction",
    "reduplication",
    "consonant_harmony",
    "folk_etymology",
}


def read_utf8_text(path: Path, errors: list[str]) -> str:
    if not path.is_file():
        errors.append(f"Missing required file: {path.relative_to(ROOT)}")
        return ""
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"Invalid UTF-8 in {path.relative_to(ROOT)}: {exc}")
        return ""
    if "\ufffd" in text:
        errors.append(f"UTF-8 replacement character (U+FFFD) found in {path.relative_to(ROOT)}")
    return text


def check_clean_cell(val: str, ctx: str, errors: list[str]) -> None:
    if not isinstance(val, str) or not val.strip():
        errors.append(f"Empty or non-string value at {ctx}")
        return
    if val != val.strip():
        errors.append(f"Leading/trailing whitespace at {ctx}: {val!r}")
    for ch in val:
        if unicodedata.category(ch) == "Cc":
            errors.append(f"Control character {ch!r} at {ctx}")


def has_script_chars(text: str, ranges: list[tuple[int, int]]) -> bool:
    for ch in text:
        cp = ord(ch)
        if any(lo <= cp <= hi for lo, hi in ranges):
            return True
    return False


SCRIPT_RANGES: dict[str, list[tuple[int, int]]] = {
    "zh": [(0x4E00, 0x9FFF), (0x3400, 0x4DBF)],
    "ja": [(0x3040, 0x309F), (0x30A0, 0x30FF), (0x4E00, 0x9FFF)],
    "ko": [(0xAC00, 0xD7AF), (0x1100, 0x11FF)],
    "hi": [(0x0900, 0x097F)],
    "ar": [(0x0600, 0x06FF)],
}


def validate_concepts(errors: list[str]) -> tuple[int, int]:
    csv_path = DATA_DIR / "first_100_concepts_15_languages.csv"
    json_path = DATA_DIR / "first_100_concepts_15_languages.json"

    csv_text = read_utf8_text(csv_path, errors)
    json_text = read_utf8_text(json_path, errors)
    if not csv_text or not json_text:
        return 0, 0

    rows = list(csv.DictReader(csv_text.splitlines()))
    header = next(csv.reader(csv_text.splitlines()))
    if header != EXPECTED_CONCEPT_COLUMNS:
        errors.append(
            f"Concept CSV header mismatch.\nExpected: {EXPECTED_CONCEPT_COLUMNS}\nActual:   {header}"
        )

    if len(rows) != 100:
        errors.append(f"Expected 100 concepts in CSV, found {len(rows)}")

    seen_ids: set[str] = set()
    seen_categories: set[str] = set()
    for idx, row in enumerate(rows, start=1):
        cid = row.get("concept_id", "")
        if cid in seen_ids:
            errors.append(f"Duplicate concept_id in CSV: {cid}")
        seen_ids.add(cid)
        cat = row.get("category", "")
        seen_categories.add(cat)
        if cat not in EXPECTED_CATEGORIES:
            errors.append(f"Unexpected category {cat!r} on row {idx} ({cid})")

        for col in EXPECTED_CONCEPT_COLUMNS:
            val = row.get(col, "")
            check_clean_cell(val, f"concepts CSV row {idx} ({cid}).{col}", errors)

        for lang_code, ranges in SCRIPT_RANGES.items():
            val = row.get(lang_code, "")
            if val and not has_script_chars(val, ranges):
                errors.append(
                    f"Script sanity check failed for {cid}.{lang_code}: {val!r}"
                )

    missing_cats = EXPECTED_CATEGORIES - seen_categories
    if missing_cats:
        errors.append(f"Missing expected categories: {sorted(missing_cats)}")

    try:
        payload = json.loads(json_text)
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in {json_path.name}: {exc}")
        return len(rows), len(EXPECTED_LANGUAGES)

    concepts = payload.get("concepts")
    if not isinstance(concepts, list):
        errors.append("Concept JSON missing 'concepts' list")
        return len(rows), len(EXPECTED_LANGUAGES)

    if len(concepts) != len(rows):
        errors.append(
            f"Concept count mismatch: CSV has {len(rows)}, JSON has {len(concepts)}"
        )

    for idx, (csv_row, j_item) in enumerate(zip(rows, concepts), start=1):
        reconstructed: dict[str, str] = {
            "concept_id": j_item.get("concept_id", ""),
            "category": j_item.get("category", ""),
            "concept_gloss": j_item.get("concept_gloss", ""),
        }
        langs = j_item.get("languages", {})
        if not isinstance(langs, dict):
            errors.append(f"Concept JSON item {idx} missing 'languages' object")
            continue
        if set(langs.keys()) != set(EXPECTED_LANGUAGES):
            errors.append(
                f"Concept JSON item {idx} ({reconstructed['concept_id']}) language keys mismatch"
            )
            continue
        for code in EXPECTED_LANGUAGES:
            lang_entry = langs[code]
            reconstructed[code] = lang_entry.get("term", "")
            if code in ROMANIZATION_MAP:
                reconstructed[ROMANIZATION_MAP[code]] = lang_entry.get("romanization", "")

        for col in EXPECTED_CONCEPT_COLUMNS:
            if reconstructed.get(col) != csv_row.get(col):
                errors.append(
                    f"CSV/JSON parity mismatch at concept row {idx} ({csv_row.get('concept_id')}).{col}: "
                    f"CSV={csv_row.get(col)!r} vs JSON={reconstructed.get(col)!r}"
                )

    return len(rows), len(EXPECTED_LANGUAGES)


def validate_patterns(errors: list[str]) -> int:
    csv_path = DATA_DIR / "toddler_mispronunciation_patterns.csv"
    json_path = DATA_DIR / "toddler_mispronunciation_patterns.json"

    csv_text = read_utf8_text(csv_path, errors)
    json_text = read_utf8_text(json_path, errors)
    if not csv_text or not json_text:
        return 0

    rows = list(csv.DictReader(csv_text.splitlines()))
    header = next(csv.reader(csv_text.splitlines()))
    if header != EXPECTED_PATTERN_COLUMNS:
        errors.append(
            f"Pattern CSV header mismatch.\nExpected: {EXPECTED_PATTERN_COLUMNS}\nActual:   {header}"
        )

    if len(rows) < 45:
        errors.append(f"Expected >= 45 mispronunciation patterns, found {len(rows)}")

    seen_ids: set[str] = set()
    seen_types: set[str] = set()
    for idx, row in enumerate(rows, start=1):
        pid = row.get("pattern_id", "")
        if pid in seen_ids:
            errors.append(f"Duplicate pattern_id in CSV: {pid}")
        seen_ids.add(pid)
        seen_types.add(row.get("pattern_type", ""))
        for col in EXPECTED_PATTERN_COLUMNS:
            check_clean_cell(row.get(col, ""), f"patterns CSV row {idx} ({pid}).{col}", errors)

    missing_types = CORE_PATTERN_TYPES - seen_types
    if missing_types:
        errors.append(f"Missing required core pattern types: {sorted(missing_types)}")

    try:
        payload = json.loads(json_text)
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in {json_path.name}: {exc}")
        return len(rows)

    patterns = payload.get("patterns")
    if not isinstance(patterns, list):
        errors.append("Pattern JSON missing 'patterns' list")
        return len(rows)

    if len(patterns) != len(rows):
        errors.append(
            f"Pattern count mismatch: CSV has {len(rows)}, JSON has {len(patterns)}"
        )

    for idx, (csv_row, j_item) in enumerate(zip(rows, patterns), start=1):
        for col in EXPECTED_PATTERN_COLUMNS:
            if j_item.get(col) != csv_row.get(col):
                errors.append(
                    f"CSV/JSON parity mismatch at pattern row {idx} ({csv_row.get('pattern_id')}).{col}: "
                    f"CSV={csv_row.get(col)!r} vs JSON={j_item.get(col)!r}"
                )

    return len(rows)


def validate_metadata_files(errors: list[str]) -> None:
    license_text = read_utf8_text(ROOT / "LICENSE", errors)
    if license_text and "Attribution 4.0 International" not in license_text:
        errors.append("LICENSE does not contain CC-BY-4.0 'Attribution 4.0 International' text")

    cff_text = read_utf8_text(ROOT / "CITATION.cff", errors)
    for needle in ("cff-version:", "WordSprout", "https://wordsprout.xyz", "CC-BY-4.0"):
        if cff_text and needle not in cff_text:
            errors.append(f"CITATION.cff missing expected field/token: {needle}")

    readme_text = read_utf8_text(ROOT / "README.md", errors)
    for needle in ("https://wordsprout.xyz", "id6759210771", "CC-BY-4.0", "diagnosis"):
        if readme_text and needle not in readme_text:
            errors.append(f"README.md missing expected attribution/disclaimer token: {needle}")


def main() -> int:
    errors: list[str] = []
    concept_count, lang_count = validate_concepts(errors)
    pattern_count = validate_patterns(errors)
    validate_metadata_files(errors)

    if errors:
        print(f"VALIDATION FAILED with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"VALIDATION PASSED: {concept_count} concepts x {lang_count} languages "
        f"(+ 5 romanization columns), {pattern_count} toddler mispronunciation patterns, "
        f"UTF-8 clean, 100% CSV/JSON parity, LICENSE/CITATION.cff/README verified."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
