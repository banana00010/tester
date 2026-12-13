# tester
this is my fun attempt at vibecoding a language lol

## How the repo is laid out

Everything about the language is **data first**. The JSON files in [`data/`](data/) are the single source of truth; the docs, the website dictionary and the translator are generated from them, so they can never disagree.

| Folder | What it holds | Edit by hand? |
|---|---|---|
| [`data/lexicon/`](data/lexicon/) | The dictionary: one JSON file per section, one entry per line (word, part of speech, meaning, etymology, gender) | yes |
| [`data/languages.json`](data/languages.json) | Language codes used in etymologies (`es`, `no`, `sla` ...) | yes |
| [`data/phonology.json`](data/phonology.json) | Vowels, consonants and the syllable grid (also drives the Shibo code chart) | yes |
| [`data/gender.json`](data/gender.json) | The gender policy: which word sets may be gendered (see [`ringa/07-gender.md`](ringa/07-gender.md)) | yes |
| [`data/schema/`](data/schema/) | JSON Schemas for every data file (editors such as VS Code use them for autocomplete) | yes |
| [`ringa/`](ringa/) | The hand-written docs (grammar, lessons, script ...). `{{table:...}}` and `{{words}}` placeholders are filled from `data/` | yes |
| [`tools/`](tools/) | Checkers, generators and tests | yes |
| `docs/` | The website. `docs/ringa/`, `docs/data/`, `docs/translator.html` and the font copies are **generated** and not in git | only the hand-written pages |

### A dictionary entry

```json
{"word": "kasuteru", "pos": "n", "meaning": "castle", "etymology": {"la": "castellum", "nl": "kasteel", "en": "castle", "es": "castillo", "comment": "l→r"}}
```

`etymology` is keyed by language code (ISO 639-1 where one exists), with the source word as the value and an optional `comment`. Words for people may carry `"gender"` (`m`, `f` or `n`) and `"genderSet"`; [`ringa/07-gender.md`](ringa/07-gender.md) explains the rules. A word appears in full once; another section can list it again with `{"see": "word"}`.

### After editing

```sh
pip install jsonschema markdown        # once
python3 tools/format_data.py           # tidy the JSON layout
python3 tools/build_all.py             # validate, check the language, build everything, run the translator test
cd docs && python3 -m http.server      # preview the site, reference pages under /ringa/
```

`python3 tools/check_ringa.py --candidate WORD ...` checks new word ideas against the phonology and the dictionary.

## Website

The Ringa website lives in [`docs/`](docs/) as plain static HTML (home, dictionary, lessons, Shibo script, texts, translator, and the reference docs). It is published by GitHub Actions ([`.github/workflows/site.yml`](.github/workflows/site.yml)): every push to `main` checks the data against its schemas, checks the language, builds all generated files, tests the Shibo fonts and the translator, and deploys `docs/` to GitHub Pages. Pull requests run the same checks without deploying. GitHub Pages must be set to **Settings → Pages → Source: GitHub Actions**.

Word suggestions from the website's **Suggest a word** page arrive as GitHub issues. A second workflow ([`.github/workflows/word-suggestion.yml`](.github/workflows/word-suggestion.yml), no AI) adds the issue's dictionary line to `data/lexicon/34-suggested-words.json` with [`tools/add_suggestion.py`](tools/add_suggestion.py), runs the checks, and opens a pull request credited to the suggester that closes the issue; if something is wrong it comments on the issue instead. It needs **Settings → Actions → General → Workflow permissions → Allow GitHub Actions to create and approve pull requests**.

Commit only sources (`data/`, `ringa/`, `tools/`, the hand-written pages in `docs/`): the site rebuilds on deploy.
