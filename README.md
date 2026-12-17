# GameVerse Docs

Developer + platform documentation and branding for the GameVerse
ecosystem, extracted 2026-12-17 from `Gameverse`, `GameVerse-SDK`, and
`GameVerse-Engine` (provenance: `PROVENANCE.md`). Local repo contents
only — not published/uploaded yet; docs-site launch is the split trigger
(roadmap §3).

## Modules (each versioned separately, SemVer + `<module>/v<version>`)

| Module | Path | Contents |
|---|---|---|
| developer-guide | `docs/developer/` | Getting started, C++ SDK API, compatibility, `.gvpkg` format, scene game development |
| engine-guide | `docs/engine/` | Engine architecture, module API, package format, consuming from the app |
| platform-guide | `docs/platform/` | Platform architecture, API, hybrid/generic runtime, area streaming, voice, deployment, security, limitations |
| ecosystem | `docs/ecosystem/` | Ecosystem audit + roadmap, auditor flow, native package/session migration |
| branding | `branding/` | Logo/app-icon/GV-coin assets, design tokens (JSON+CSS), brand rules |
| signing | `docs/signing/` | Package Ed25519 signing, Android release signing, key management |
| versioning | `docs/VERSIONING.md` | Per-module versioning + compatibility matrix |
| site | `site/` | Static docs landing page (no build step) |
| checks | `tools/` | `check_modules.py`, `check_links.py` |

## Check

```sh
python3 tools/check_modules.py
python3 tools/check_links.py
python3 -m unittest discover -s tests
```

## Honest limits

Some platform pages are early-phase snapshots (e.g. Phase-1
`ARCHITECTURE`/`API_REFERENCE`/`KNOWN_LIMITATIONS`) kept for provenance —
the ecosystem audit is the current-state source. No license file yet:
distribution terms are the owner's decision. No domain/docs-site
hosting yet.
