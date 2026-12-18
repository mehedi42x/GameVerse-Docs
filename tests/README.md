# GameVerse-Docs tests

`test_docs.py` — stdlib `unittest` checks for this repo: `modules.json`
contract (`tools/check_modules.py`), relative Markdown links
(`tools/check_links.py`), and branding token consistency.

Run from the repo root:

```sh
python3 -m unittest discover -s tests -v
python3 tools/check_modules.py
python3 tools/check_links.py
```

Canonical copies of `check_modules.py` / `check_links.py` live in
GameVerse-Tools; the copies here are kept byte-identical (see the
header note in each file). No GameVerse-Test checkout exists locally,
so emulator/device tests are not run from here.
