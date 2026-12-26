---
name: create-character-pack
description: Guide for creating or updating a downloadable character pack under characters/<id>/ in Vasitos/chibi-extensions.
---

# Creating a Character Pack (`.chibipack`)

1. Create `characters/<slug>/` with lowercase kebab-case `<slug>`.
2. Place `512×512` transparent RGBA PNG sprites inside `characters/<slug>/sprites/` (at minimum `idle.png`).
3. Create `characters/<slug>/character.toml` with:
   - `name`, `author`, `version` (SemVer, e.g. `"1.0.0"`), `description`
   - `[sprites]`, optional `[animations]`, optional `[[skins]]`, optional `[theme]`, required `[license]`, `[phrases]`, and optional `[voice]` (synthesized calls for characters that do not talk, app 3.19+; see `docs/EXTENSIONS_GUIDE.md`).
4. If updating an existing character, always bump `version` so Chibi Studio notifies installed users.
5. Run `python3 scripts/build_catalog.py --validate` before pushing.
6. If a new engine capability or pose key is needed, implement it in `Vasitos/chibi-companion` first.
