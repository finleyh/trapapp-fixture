# Notes for coding agents

- Python 3.11. Run the tests with `python -m pytest -q` before you propose a change.
- Format with `ruff format`; keep lines under 100 characters.
- The web page is plain JavaScript: no build step, no bundler.
- `legacy/` is kept for reference and nothing imports it.
- Do not add dependencies without saying why in the change description.
