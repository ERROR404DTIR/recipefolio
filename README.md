<div align="center">

<img src="assets/flow.svg" alt="RecipeFolio workflow" width="100%">

# RecipeFolio

**Keep recipes in a plain JSON file and scale ingredient quantities when you cook for a different number of people.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-8b9cfb)

</div>

## Why it exists

Recipe notes often live in scattered documents. RecipeFolio stores structured ingredients in one readable file and recalculates quantities when serving sizes change.

## Features

- Store recipes as readable JSON that can be backed up or edited by hand.
- Scale numeric ingredient quantities to a new serving count.
- Search recipe names and tags without a remote account.
- Reject malformed ingredient quantities and invalid serving counts.

## Quick start

Python 3.10 or newer. Python standard library only.

~~~bash
python3 main.py add "Lentil soup" --servings 4 --ingredient "200 g lentils" --ingredient "1 onion"
python3 main.py list --search lentil
python3 main.py show "Lentil soup" --servings 6
~~~

Run `python3 main.py --help` for the command reference.

## Tests

~~~bash
python3 -m unittest discover -s tests -v
~~~

## Project layout

- `main.py` — command-line application.
- `tests/test_main.py` — regression tests using temporary or in-memory data.
- `assets/flow.svg` — animated workflow graphic.
- `LICENSE` — MIT.

## Privacy

All records stay in local files or a local SQLite database. No network connection or API key is required.

## Contributing

Include a small reproducible test case with bug reports and run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
