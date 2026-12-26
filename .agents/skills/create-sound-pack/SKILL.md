---
name: create-sound-pack
description: Guide for creating a standalone .chibisound pack under sounds/<id>/ in Vasitos/chibi-extensions.
---

# Creating a Standalone Sound Pack (`.chibisound`)

1. Create `sounds/<slug>/soundpack.toml` with `id`, `name`, `author`, `version`, and `description`.
2. Prefer zero-RAM synthesized chimes using `[[timer_notes]]` and `[[ping_notes]]` (`start_s`, `dur_s`, `freq_hz`, `gain`, `wave = "bell" | "crystal" | "zen" | "soft_square" | "warm_pad"`).
3. Optionally include small PCM `.wav` files (`timer_wav`, `ping_wav`, total archive ≤ 16 MiB).
4. Validate with `python3 scripts/build_catalog.py --validate`.
