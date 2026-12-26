---
name: create-plugin-ext
description: Guide for creating a sandboxed VS Code-style .chibiext plugin under plugins/<id>/ in Vasitos/chibi-extensions.
---

# Creating a Sandboxed Plugin (`.chibiext`)

1. Create `plugins/<slug>/extension.toml` with `id`, `name`, `author`, `version`, `description`, `min_app_version = "3.15.0"`.
2. Declare **only** the minimal `capabilities` required: `bubbles`, `poses`, `particles`, `sounds`, `toys`, `menu`.
3. Declare `activation_events` (`on_startup`, `on_activity:gaming|studying|music|watching|chatting`, `on_pomodoro_finish`, `on_interval:<mins>`, `on_command:<id>`).
4. Add `[[rules]]` with `on`, `cooldown_secs`, optional `pose`, `phrases`, `particles`, `play_sound`, or `spawn_toy`.
5. If a new event or capability is needed, implement it in `Vasitos/chibi-companion` (`src/plugin_host.rs`) first.
6. Validate with `python3 scripts/build_catalog.py --validate`.
