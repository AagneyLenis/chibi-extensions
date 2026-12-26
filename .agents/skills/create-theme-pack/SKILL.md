---
name: create-theme-pack
description: Guide for creating a standalone .chibitheme pack under themes/<id>/ in Vasitos/chibi-extensions.
---

# Creating a Standalone Theme Pack (`.chibitheme`)

1. Create `themes/<slug>/theme.toml` with `id`, `name`, `author`, `version`, `description`, and `[theme]`.
2. In `[theme]`, set `is_dark`, `motif` (`default|petals|flowers|leaves|stars|hearts|sparkles`), `animated_background`, `icon_style` (`default|floral`), `corner_radius` (`6..=18`), `particle_colors`, and hex `#RRGGBB` palette colors (`bg`, `surface`, `hover`, `border`, `text`, `text_muted`, `accent`, `accent_hover`, `accent_text`, `bubble_bg`, `bubble_border`, `bubble_text`).
3. Optionally include an OFL font (`font.ttf` or `font.otf`, ≤ 2 MiB) in `themes/<slug>/` and reference `font = "font.ttf"`.
4. Verify contrast between `text`/`bg` and `accent_text`/`accent`, then run `python3 scripts/build_catalog.py --validate`.
