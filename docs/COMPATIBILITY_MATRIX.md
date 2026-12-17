# Compatibility matrix

| Axis | Version | Source of truth |
|---|---|---|
| Engine | 0.1.0 (per-module SemVer) | GameVerse-Engine `modules.json` |
| SDK | 0.1.0, host-import ABI v1 | GameVerse-SDK `modules.json` |
| Package format | `.gvpkg` formatVersion 2 | SDK `docs/PACKAGE_FORMAT.md` |
| Min engine for SDK packages | 0.1.0 | SDK `include/gv/sdk_version.hpp` |
| Docs | 0.1.0 (per-module) | this repo `modules.json` |
| Tools | 0.1.0 (per-module) | GameVerse-Tools `modules.json` |
| Scene format (Studio) | v4 (v3 compatible) | `docs/developer/GAME_DEVELOPMENT.md` |

Policy: old game packages keep running; SDK backward compatible within
a major; deprecations announced one minor ahead; app accepts current +
previous package-format major; API versioning `/api/v1` with ≥6 months
support after a successor (roadmap §8 — not yet live, do not claim it).
Update this table in the same change that bumps any axis.
