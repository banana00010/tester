# tester
this is my fun attempt at vibecoding a language lol

## Website

The Ringa website lives in [`docs/`](docs/) as plain static HTML (home, dictionary, lessons, Shibo script, texts). To publish it, turn on GitHub Pages with **Deploy from a branch → main → /docs**. To preview locally: `cd docs && python3 -m http.server`.

After editing `ringa/03-lexicon.md` or `ringa/02-grammar.md`, run `python3 tools/check_ringa.py` and then `python3 tools/build_site.py` to refresh the dictionary data and font in `docs/`.
