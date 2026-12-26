# CLAUDE.md

@AGENTS.md

AGENTS.md (imported above) is the canonical guide: extension formats, privacy and licensing, verification and release model. This file adds what Claude must keep in mind on top of it.

## Chibi Companion is a microkernel; this repo holds its extensions

- **Kernel:** `../chibi-companion` (Rust). `PluginHost` (`src/plugin_host.rs`) sends events to plugins, checks each resulting action against the declared `capabilities`, and silently drops the undeclared ones.
- **Extensions:** everything here is data (TOML, images, fonts, sounds). No native code.
- Full pipeline: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Available events, poses and toys: [docs/EXTENSIONS_GUIDE.md](docs/EXTENSIONS_GUIDE.md).

## When a plugin needs something the kernel lacks

**Editing `../chibi-companion` is allowed and expected.** Do not drop the feature because the plugin format does not support it.

1. Add a generic event, action, pose, toy or setting to the kernel, following `../chibi-companion/CLAUDE.md`. Phrases and personality stay here.
2. Set the plugin's `min_app_version` to the companion release that will include it.
3. Update `docs/EXTENSIONS_GUIDE.md` and `.agents/skills/create-plugin-ext/SKILL.md`.
4. Release the companion first; push the plugin here afterwards.

The kernel ignores unknown events, poses and toys without an error, and `min_app_version` is not enforced by the app. A typo or an old app therefore looks like a plugin that does nothing: check names against `src/plugin_host.rs`.

## Before pushing

- Pushing to `main` publishes to every user within seconds. Show a preview and get an explicit yes first.
- Bump `version` in the manifest of whatever changed, or Chibi Studio will not offer the update.
- Declare only the capabilities the rules use, and make privacy claims in `description` match what the kernel really does.
- Run `python3 scripts/build_catalog.py --validate`.
