# Multilingual Early First-Words & Toddler Phonetics Reference Dataset

An open, **CC-BY-4.0** reference dataset mapping **100 high-frequency early toddler concepts across 15 languages** (including romanization for non-Latin scripts) alongside **52 cross-linguistic toddler pronunciation simplification patterns**.

Curated and published by **[WordSprout](https://wordsprout.xyz)** as a free open-data resource for linguists, educators, multilingual families, NLP/speech developers, and researchers.

> **Important Non-Diagnostic Disclaimer:** Early speech and vocabulary timelines vary widely across individual children, cultures, and multilingual households. This dataset is intended strictly for **cultural, educational, computational linguistics, and family memory-journaling reference**—never for clinical screening, speech-language pathology assessment, or medical diagnosis. If you have questions about a child's speech or hearing development, please consult a qualified pediatrician or licensed speech-language pathologist.

---

## Dataset Overview

| File | Format | Records | Description |
| --- | --- | --- | --- |
| [`data/first_100_concepts_15_languages.csv`](data/first_100_concepts_15_languages.csv) | CSV (UTF-8) | 100 concepts | Flat tabular mapping across 15 languages + 5 romanization columns |
| [`data/first_100_concepts_15_languages.json`](data/first_100_concepts_15_languages.json) | JSON (UTF-8) | 100 concepts | Structured metadata + nested per-language terms and romanizations |
| [`data/toddler_mispronunciation_patterns.csv`](data/toddler_mispronunciation_patterns.csv) | CSV (UTF-8) | 52 patterns | Cross-linguistic toddler speech simplification examples |
| [`data/toddler_mispronunciation_patterns.json`](data/toddler_mispronunciation_patterns.json) | JSON (UTF-8) | 52 patterns | Structured metadata + pattern entries with exact CSV parity |
| [`scripts/validate_dataset.py`](scripts/validate_dataset.py) | Python 3 | — | Zero-dependency validator for UTF-8, schema, scripts, and CSV/JSON parity |

### Semantic Categories (10 Categories × 10 Concepts = 100 Concepts)

- **People** (`C001`–`C010`): mother/mommy, father/daddy, baby, grandma, grandpa, sister, brother, friend, child/kid, teacher
- **Food & Drink** (`C011`–`C020`): water, milk, banana, apple, bread, rice, cookie/biscuit, cheese, egg, juice
- **Animals** (`C021`–`C030`): dog, cat, bird, fish, duck, cow, pig, bear, rabbit/bunny, butterfly
- **Nature** (`C031`–`C040`): sun, moon, star, rain, tree, flower, sky, cloud, wind, snow
- **Daily Routines** (`C041`–`C050`): bath, bed, diaper/nappy, bottle, spoon, cup, shoe, hat, soap, blanket
- **Action Words** (`C051`–`C060`): eat, drink, sleep, play, go, come, open, look/see, hug, jump
- **Social/Polite** (`C061`–`C070`): hello/hi, bye-bye/goodbye, please, thank you, yes, no, more, all done/finished, sorry, goodnight
- **Body** (`C071`–`C080`): hand, foot, eye, nose, mouth, ear, belly/tummy, head, hair, tooth
- **Objects** (`C081`–`C090`): ball, book, car, bus, house/home, door, chair, key, phone, light
- **Feelings** (`C091`–`C100`): happy, sad, angry/mad, tired/sleepy, hungry, thirsty, scared/afraid, hot, cold, hurt/ouch

---

## Languages Covered (15 Languages)

| ISO 639-1 | Language | Script | Romanization Column |
| --- | --- | --- | --- |
| `en` | English | Latin | — |
| `es` | Spanish | Latin | — |
| `fr` | French | Latin | — |
| `de` | German | Latin | — |
| `pt` | Portuguese | Latin | — |
| `it` | Italian | Latin | — |
| `zh` | Mandarin Chinese | Simplified Chinese (Han) | `zh_pinyin` (Hanyu Pinyin with tone marks) |
| `ja` | Japanese | Hiragana / Katakana | `ja_romaji` (Modified Hepburn) |
| `ko` | Korean | Hangul | `ko_romanization` (Revised Romanization) |
| `hi` | Hindi | Devanagari | `hi_romanization` (Standard Latin transliteration) |
| `tl` | Tagalog | Latin | — |
| `vi` | Vietnamese | Latin (Quốc ngữ) | — |
| `ar` | Arabic | Arabic | `ar_romanization` (Standard Latin transliteration) |
| `sw` | Swahili | Latin | — |
| `nl` | Dutch | Latin | — |

---

## Sample Data

### Early Concepts Sample (`first_100_concepts_15_languages.csv`)

| ID | Category | Gloss | `en` | `es` | `fr` | `zh` (`zh_pinyin`) | `ja` (`ja_romaji`) | `ko` (`ko_romanization`) | `ar` (`ar_romanization`) | `sw` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `C001` | People | mother / mommy | mama | mamá | maman | 妈妈 (`māma`) | ママ (`mama`) | 엄마 (`eomma`) | ماما (`mama`) | mama |
| `C011` | Food & Drink | water | water | agua | eau | 水 (`shuǐ`) | みず (`mizu`) | 물 (`mul`) | ماء (`ma'`) | maji |
| `C021` | Animals | dog | dog | perro | chien | 狗狗 (`gǒugou`) | いぬ (`inu`) | 강아지 (`gangaji`) | كلب (`kalb`) | mbwa |
| `C033` | Nature | star | star | estrella | étoile | 星星 (`xīngxing`) | ほし (`hoshi`) | 별 (`byeol`) | نجمة (`najma`) | nyota |
| `C064` | Social/Polite | thank you | thank you | gracias | merci | 谢谢 (`xièxie`) | ありがとう (`arigatō`) | 고마워 (`gomawo`) | شكرا (`shukran`) | asante |

### Toddler Pronunciation Simplification Patterns Sample (`toddler_mispronunciation_patterns.csv`)

| ID | Language | Target Word | Toddler Form | Pattern Type | Phonological Note |
| --- | --- | --- | --- | --- | --- |
| `P001` | English (`en`) | spaghetti | pasghetti | `metathesis` | Transposes `/s/` and `/p/` across the first syllable boundary to avoid `/sp/`. |
| `P011` | English (`en`) | spoon | poon | `cluster_reduction` | Deletes initial `/s/` from the `/sp/` consonant cluster. |
| `P022` | English (`en`) | water | wawa | `reduplication` | Duplicates the initial CV syllable `/wa/`. |
| `P032` | English (`en`) | dog | gog | `consonant_harmony` | Regressive velar assimilation changes initial `/d/` to `/g/` to match final `/g/`. |
| `P041` | English (`en`) | butterfly | flutterby | `folk_etymology` | Reinterprets an opaque compound using familiar words (`flutter` + `by`). |
| `P029` | Mandarin (`zh`) | 吃饭 (`chīfàn`) | 饭饭 (`fànfan`) | `reduplication` | Reduplicates the core noun syllable `fàn` in child-directed Mandarin. |

---

## Quickstart Usage Examples

### Python (Standard Library)

```python
import csv
import json
from pathlib import Path

# Load concepts from CSV
with Path("data/first_100_concepts_15_languages.csv").open(encoding="utf-8") as f:
    concepts = list(csv.DictReader(f))

water = next(c for c in concepts if c["concept_id"] == "C011")
print(water["en"], water["es"], water["zh"], water["zh_pinyin"], water["sw"])
# -> water agua 水 shuǐ maji

# Load mispronunciation patterns from JSON
patterns_doc = json.loads(
    Path("data/toddler_mispronunciation_patterns.json").read_text(encoding="utf-8")
)
metathesis = [p for p in patterns_doc["patterns"] if p["pattern_type"] == "metathesis"]
print(f"Found {len(metathesis)} metathesis examples.")
```

### JavaScript / Node.js

```javascript
import fs from "node:fs";

const dataset = JSON.parse(
  fs.readFileSync("data/first_100_concepts_15_languages.json", "utf8")
);

const animals = dataset.concepts.filter((c) => c.category === "Animals");
for (const item of animals.slice(0, 3)) {
  console.log(
    `${item.concept_id} (${item.concept_gloss}):`,
    item.languages.en.term,
    "/",
    item.languages.ja.term,
    `(${item.languages.ja.romanization})`
  );
}
```

---

## Validation

Run the zero-dependency validation script to verify UTF-8 integrity, schema completeness, script sanity, metadata files, and exact CSV/JSON parity:

```bash
python3 scripts/validate_dataset.py
```

---

## Methodology & Linguistic Notes

- **Register choice:** Entries prioritize everyday, child-directed, or early toddler spoken equivalents rather than formal written synonyms (for example, Japanese entries use Hiragana/Katakana rather than complex Kanji, and Mandarin includes natural child-directed forms like `狗狗` and `抱抱`).
- **Regional variation:** Major languages naturally span multiple regional dialects (for example, Spanish `plátano` / `banana`, Portuguese `mamãe` / `mãe`, Arabic dialectal vs. Modern Standard forms). Each row provides a single widely understood representative term to keep tabular lookups unambiguous.
- **No clinical claims:** Age-era notes in the pronunciation simplification file describe general, widely observed early-childhood speech tendencies and do not represent diagnostic thresholds.

---

## License & Citation

This dataset is released under the **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)** license. See [`LICENSE`](LICENSE) for the full legal text.

You are free to share and adapt this dataset for any purpose, including commercial and academic projects, provided you give appropriate attribution to **WordSprout (`https://wordsprout.xyz`)**.

Machine-readable citation metadata is provided in [`CITATION.cff`](CITATION.cff):

```bibtex
@dataset{wordsprout_multilingual_first_words_2026,
  author       = {{WordSprout}},
  title        = {{Multilingual Early First-Words \& Toddler Phonetics Reference Dataset}},
  year         = {2026},
  version      = {1.0.0},
  license      = {CC-BY-4.0},
  url          = {https://github.com/KeNFT1/multilingual-first-words-dataset},
  note         = {Published by WordSprout (https://wordsprout.xyz)}
}
```

---

## About WordSprout

This open dataset was created by **[WordSprout](https://wordsprout.xyz)**—a private, multilingual baby first-words journal and keepsake app for parents and bilingual families ([WordSprout on the iOS App Store](https://apps.apple.com/app/id6759210771)). We maintain this dataset openly so families, educators, linguists, and developers can explore early cross-linguistic vocabulary freely.
