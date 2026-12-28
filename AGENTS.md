# AGENTS.md — Guide for AI Coding Agents (`Vasitos/chibi-extensions`)

## Repository Role & Cross-Repo Boundary

This repository (`Vasitos/chibi-extensions`) is the **official, zero-Rust-build extensions catalog** for **[Chibi Companion](https://github.com/Vasitos/chibi-companion)**.

- **Core App Repository:** `https://github.com/Vasitos/chibi-companion` (local sibling: `../chibi-companion`).
- **Rule of thumb:**
  - New or updated **characters** (`characters/<id>/`), **standalone themes** (`themes/<id>/`), **sound packs** (`sounds/<id>/`), and **declarative plugins** (`plugins/<id>/`) belong **here**.
  - Changes that require new Rust engine capabilities (new `PluginCapability`, new `PluginEvent`, new `ThemeMotif` / `ThemeIconStyle`, new `SpriteKey`) must be implemented in **`Vasitos/chibi-companion`** first, and the extension manifest here must set `min_app_version` accordingly.

## Extension Formats

1. **Characters (`characters/<id>/`) → `<id>.chibipack`**
   - Required: `character.toml`, `sprites/idle.png` (`512×512` RGBA).
   - Optional: additional poses (`sprites/*.png`), alternate skins (`skins/<skin_id>/*.png`), `[theme]` (+ `theme/font.ttf`), `[license]`, `[animations]`.
   - Always include `[license]` and bump `version` (SemVer) when updating so Chibi Studio notifies existing users.
2. **Standalone Themes (`themes/<id>/`) → `<id>.chibitheme`**
   - Required: `theme.toml` (`id`, `name`, `author`, `version`, `description`, `[theme]`).
   - Optional: lightweight OFL font (`font.ttf` / `font.otf`, ≤ 2 MiB).
3. **Standalone Sound Packs (`sounds/<id>/`) → `<id>.chibisound`**
   - Required: `soundpack.toml` (`id`, `name`, `author`, `version`, `description`, `[[timer_notes]]` / `[[ping_notes]]` or `timer_wav` / `ping_wav`).
4. **Sandboxed Plugins (`plugins/<id>/`) → `<id>.chibiext`**
   - Required: `extension.toml` following the VS Code-style Microkernel schema (`id`, `name`, `author`, `version`, `min_app_version`, `capabilities`, `activation_events`, `[[rules]]`).
   - Only declare the minimal `capabilities` needed (`bubbles`, `poses`, `particles`, `sounds`, `toys`, `menu`).

## Privacy & Licensing Invariants

- Never commit private/personal packs unless explicitly authorized for public distribution.
- Respect `[license]` restrictions (e.g. `kiku` is `vasitos-exclusive`).
- Always use `assets/app-icon.png` as the `.chibipack` archive `icon.png`.

## README

- `README.md` (English) and `README.es.md`: keep both in step, and add every new extension to their lists. Their demos are `assets/demos/ext-*.webp`.
- A push that only changes docs still republishes the catalog. Add `[skip ci]` to its commit message to avoid it.

## Verification Command

Always run before committing or pushing:

```bash
python3 scripts/build_catalog.py --validate
```

## Release Model

- Every push to `main` runs `.github/workflows/publish-catalog.yml`, which validates all packs, builds `.chibipack`, `.chibitheme`, `.chibisound`, `.chibiext`, and `extensions.json` with SHA-256 checksums, and updates the rolling `catalog` GitHub Release (`--clobber`).
- Every published version stays available: the script also packs the last 5 older versions of each character from the git history (`<id>-<version>.chibipack`) so users can go back, and lists the hash of all of them (`known_hashes`) so the app never auto-updates a character the user edited. Do not squash or rewrite `main`, and never change a pack without bumping its `version`.
- `mochi-cat`, `reizon`, `rias` and `sunny-star` ship inside the app (`../chibi-companion/characters/`) and do not belong here.
- Zero Rust compilation; updates go live in Chibi Studio within ~15 seconds.
