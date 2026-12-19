# Contributing

Thanks for helping people learn system design. Small fixes are as welcome as new demos.

## Ways to help

- Fix a typo, a wrong claim or an unclear sentence in a concept page.
- Improve a diagram or an analogy.
- Add a missing demo or improve an existing one.
- Add or improve tests.
- Pick an issue labelled [good first issue](../../labels/good%20first%20issue).

If you are about to do something large, open an issue first so we can agree on it.

## Fix or improve a concept

1. Fork the repo and create a branch, for example `fix/dns-ttl-wording`.
2. Edit the concept's `README.md`. Keep the nine sections and the order:
   definition, analogy, diagram, how it works, trade-offs, real-world example, AI-era note, three interview questions, links.
3. Write in plain English: short sentences, and explain any jargon the first time.
4. Be accurate. Prefer "often" and "usually" to absolute claims. Do not add claims you cannot verify.
5. Keep the real-world examples generic (for example "a food delivery app at dinner time"). No company logos or claims about specific companies.
6. Check that the Mermaid diagram renders in the GitHub preview.

## Add or change a demo

Demos live next to the concept as `demo.py` and `test_demo.py`.

- Python 3.10 or newer, **standard library only**.
- No network calls, no API keys. Everything runs offline.
- Under about 150 lines, readable, commented for beginners, with type hints.
- `python demo.py` prints a clear before and after.
- `test_demo.py` uses `unittest`. Keep tests fast and deterministic: pass time in as a number, and do not rely on real sleeping or random numbers without a seed.
- If you add a demo to a concept, update the "Demo" column in the main `README.md` index.

## Add a new concept

The 50 concepts and their numbers match the video, so we do not renumber them. Open an issue to discuss ideas for extra material. It may fit better as a bonus page or an extension of an existing concept.

## Check your work

From the repo root:

```bash
python scripts/check_structure.py   # folders, sections, links
python scripts/run_all_tests.py     # every demo's tests
```

Both run automatically on every push and pull request.

`check_structure.py` also fails when a `demo.py` is longer than 150 lines, or when a `demo.py` or `test_demo.py` imports anything outside the standard library (it uses `sys.stdlib_module_names`, so run it with Python 3.10 or newer). Importing `demo` from the test next to it is fine. The error names the file and the import.

## Conventions

- Folders are `NN-kebab-name`. Files are `README.md`, `demo.py` and `test_demo.py`.
- One topic per pull request, with a short description of what changed and why.
- Be kind in reviews. See the [Code of Conduct](CODE_OF_CONDUCT.md).
- Contributions are released under the [MIT License](LICENSE).
