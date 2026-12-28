# Extensions Reference Guide

This repository supports **4 extension formats**, all validated and packaged by `scripts/build_catalog.py`.

## 1. Character Packs (`characters/<id>/` → `.chibipack`)

Required files:
- `character.toml`
- `sprites/idle.png` (`512×512` transparent RGBA PNG or WebP)

Optional directories:
- `sprites/*.png` — up to 30 semantic poses + animation frames
- `skins/<skin-id>/*.png` — alternate outfits overriding base poses
- `theme/font.ttf` (or `.otf`) — lightweight OFL font (≤ 2 MiB)

Key sections in `character.toml`:
- Metadata: `name`, `author`, `version` (SemVer), `description`, `default_size`, `high_drop_threshold_px`, `extension_group` (`"official"` or `"unofficial"`: the section of the Extensions tab, app 3.23+; without it, unofficial)
- `[sprites]`, `[animations]`, `[[skins]]`
- `[theme]` — optional character-specific UI palette, `motif`, `animated_background`, `icon_style`, `corner_radius`, `font`
- `[license]` — required license & permissions metadata (`id`, `name`, `holder`, `allow_in_app`, `allow_other_apps`, `allow_derivatives`, `allow_redistribution`, `allow_commercial`, `summary`)
- `[phrases]` — localized dialogue arrays. `ball_ready`, `ball_throw`, `ball_catch` and `ball_win` are used while playing catch over Chibi Link, and `game_invite`, `game_accept`, `game_win`, `game_lose`, `tag_chase`, `tag_run`, `dance_off`, `versus` and `movie` in the mini games between chibis (app 3.20+; older apps ignore them); without them the app speaks its own default lines
- `[voice]` — optional sounds for characters that do not talk (app 3.19+; older apps ignore it). `calls` is a list of note groups, using the same notes as sound packs; one is played at random with each of the character's own phrases. Keep calls under 1 second. See `characters/endercito/`.

## 2. Standalone Theme Packs (`themes/<id>/` → `.chibitheme`)

Directory: `themes/<id>/theme.toml` (+ optional `font.ttf` / `font.otf`).

```toml
id = "cyberpunk-neon"
name = "Cyberpunk Neon"
author = "Vasitos"
version = "1.0.0"
description = "Dark synthwave aesthetic with cyan/magenta accents and neon sparks."

[theme]
name = "Cyberpunk Neon"
is_dark = true
motif = "sparkles"            # default | petals | flowers | leaves | stars | hearts | sparkles
animated_background = true
icon_style = "default"        # default | floral
corner_radius = 8             # clamped 6..=18
particle_colors = ["#00F5D4", "#FF2E97", "#9B5DE5", "#FEE440"]
bg = "#0D0B1A"
surface = "#16122B"
hover = "#231D42"
border = "#3B2E66"
text = "#F2F5FF"
text_muted = "#A4A9D6"
accent = "#00E5C8"
accent_hover = "#FF3B9A"
accent_text = "#0B0A14"
bubble_bg = "#15112A"
bubble_border = "#00E5C8"
bubble_text = "#F2F5FF"
```

## 3. Standalone Sound Packs (`sounds/<id>/` → `.chibisound`)

Directory: `sounds/<id>/soundpack.toml` (+ optional `.wav` files, total ≤ 16 MiB).

Prefer zero-RAM synthesized chimes using `[[timer_notes]]` and `[[ping_notes]]`:
- `start_s`, `dur_s`, `freq_hz`, `gain`
- `freq_end_hz` — optional pitch the note slides to (app 3.19+; older apps play a steady note)
- `wave`: `"bell"` | `"crystal"` | `"zen"` | `"soft_square"` | `"warm_pad"`

## 4. Sandboxed Plugins (`plugins/<id>/` → `.chibiext`)

Directory: `plugins/<id>/extension.toml`.

```toml
id = "dev-cheerleader"
name = "Dev Cheerleader"
author = "Vasitos & AagneyJLenis"
version = "1.0.0"
description = "Cheers you on while coding and celebrates completed Pomodoro blocks."
min_app_version = "3.15.0"
capabilities = ["bubbles", "poses", "particles"]
activation_events = ["on_activity:studying", "on_pomodoro_finish"]

[[rules]]
on = "on_pomodoro_finish"
cooldown_secs = 30.0
pose = "dance"
pose_secs = 4.5
phrases = ["Focus block complete! Time for a well-earned break."]
bubble_secs = 5.0
particles = "heart"
particle_count = 6
```

### Available Capabilities
- `bubbles` — display speech bubbles (`phrases`)
- `poses` — trigger companion poses (`pose`: `wave`, `happy`, `jump`, `wink`, `dance`, `drinking`, `snack`, `relax`, `surprised`, `shy`, `pout`, and since 3.18.0 `curious`)
- `particles` — spawn particle bursts (`heart`, `sparkle`, `music_note`)
- `sounds` — play a gentle notification chime (`play_sound = true`)
- `toys` — toss interactive desktop toys (`ball`, `cookie`, and since 3.18.0 `yarn`, `watering_can`)
- `menu` — add entries to the chibi's right-click menu, under Plugins (3.18.0+), with `[[contributes.commands]]` (`id`, `label`); each runs the rules with `on = "on_command:<id>"`

### Available Activation Events
- `on_startup` (3.18.0+) — once per app launch, after the intro
- `on_activity:gaming` | `on_activity:studying` | `on_activity:music` | `on_activity:watching` | `on_activity:chatting`
- `on_pomodoro_finish`
- `on_interval:<minutes>` (e.g. `on_interval:30`)
- `on_time:<HH:MM-HH:MM>` (3.18.0+) — once per window, in the user's local time; may cross midnight (e.g. `on_time:23:30-04:00`)
- `on_date:<MM-DD>` (3.18.0+) — once that day, every year (e.g. `on_date:12-25`)
- `on_birthday` (3.18.0+) — once on the birthday the user set in Chibi Studio under Extensions > Modules (never fires if unset)
- `on_command:<command_id>` (3.18.0+) — the user picked that menu entry
