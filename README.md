# tester
this is my fun attempt at vibecoding a language lol

## Website

The Ringa website lives in [`docs/`](docs/) as plain static HTML (home, dictionary, lessons, Shibo script, texts, translator). It is published by GitHub Actions ([`.github/workflows/site.yml`](.github/workflows/site.yml)): every push to `main` checks the language, builds the generated files, tests the translator and deploys `docs/` to GitHub Pages. Pull requests run the same checks without deploying. GitHub Pages must be set to **Settings → Pages → Source: GitHub Actions**.

Some files in `docs/` are built, not written by hand, and are not kept in git: `docs/translator.html`, `docs/data/lexicon.json`, `docs/data/lexicon.js` and the Shibo fonts in `docs/assets/`. To preview the site locally, build them first:

```sh
python3 tools/check_ringa.py
python3 tools/build_site.py
python3 tools/build_translator.py
node tools/test_translator.js
cd docs && python3 -m http.server
```

After editing `ringa/03-lexicon.md` or `ringa/02-grammar.md` there is nothing to commit besides the Markdown: the site rebuilds on deploy.
