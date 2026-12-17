# Versioning — every module separate

Same contract as GameVerse-Engine / GameVerse-SDK: each docs module has
its **own SemVer** in `modules.json` and its **own git tag**
`<module>/v<version>`; whole-repo release tag `v<docsVersion>`.
Breaking restructure/link change = major, new guide/module = minor,
correction = patch. Modules may only depend on modules in
`modules.json`; cycles forbidden. Bump: edit `modules.json`, add a
`CHANGELOG.md` entry under the module, run
`python3 tools/check_modules.py && python3 tools/check_links.py`,
tag after merge. Extracted pages keep provenance in `PROVENANCE.md`;
when a source repo changes a page, re-extract and bump that module.
