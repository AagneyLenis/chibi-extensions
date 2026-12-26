# Chibi Extensions — Official Extensions Catalog

Official, decoupled extensions catalog for **[Chibi Companion](https://github.com/Vasitos/chibi-companion)** — hosting downloadable characters (`.chibipack`), standalone themes (`.chibitheme`), sound packs (`.chibisound`), and sandboxed Microkernel plugins (`.chibiext`).

- **Core App Repository:** [github.com/Vasitos/chibi-companion](https://github.com/Vasitos/chibi-companion)
- **Live Catalog JSON:** `https://github.com/Vasitos/chibi-extensions/releases/download/catalog/extensions.json`
- **Releases:** [Rolling Catalog](https://github.com/Vasitos/chibi-extensions/releases/tag/catalog) · [v1.0.0](https://github.com/Vasitos/chibi-extensions/releases/tag/v1.0.0)

## Why a Separate Repository?

Keeping extensions decoupled from the native Rust binary means:
- Adding or updating a character, theme, sound pack, or plugin publishes in **~15 seconds** with **zero Rust builds** and **zero app version bumps**.
- Users receive extension updates directly inside **Chibi Studio → Extensions** without reinstalling Chibi Companion.
- If an extension needs a new engine capability (e.g., a new `PluginCapability`, `PluginEvent`, `ThemeMotif`, or `SpriteKey`), implement it in **[Vasitos/chibi-companion](https://github.com/Vasitos/chibi-companion)** first and set `min_app_version` here.

## Documentation

- **[Architecture & Microkernel Overview](docs/ARCHITECTURE.md)** — decoupled catalog workflow, VS Code-style Microkernel plugin host, capability sandbox, and Mermaid diagrams.
- **[Extensions Reference Guide](docs/EXTENSIONS_GUIDE.md)** — full specification for `.chibipack`, `.chibitheme`, `.chibisound`, and `.chibiext` manifests.
- **[Contributing Guide](docs/CONTRIBUTING.md)** — how to submit new packs, version updates, licensing rules, and cross-repo coordination.
- **[AGENTS.md](AGENTS.md)** — guide & skills for AI coding agents working in this repository.

## Repository Layout

```text
chibi-extensions/
├── characters/<id>/        # Downloadable characters (.chibipack)
├── themes/<id>/            # Standalone UI themes (.chibitheme)
├── sounds/<id>/            # Zero-RAM sound packs (.chibisound)
├── plugins/<id>/           # Sandboxed Microkernel plugins (.chibiext)
├── docs/                   # Architecture, schemas & contributor docs
├── scripts/
│   └── build_catalog.py    # Validator, packager & SHA-256 catalog builder
├── .github/workflows/
│   └── publish-catalog.yml # Zero-build rolling release workflow
├── .agents/skills/         # AI agent skills per extension type
└── AGENTS.md
```

## Local Validation

```bash
python3 scripts/build_catalog.py --validate
```

## Maintainers & Contributors

Created and maintained by **Vasitos** and **AagneyJLenis**.
