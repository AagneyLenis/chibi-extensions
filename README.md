<div align="center">

<img src="assets/app-icon.png" width="96" alt="Chibi Companion icon">

# Chibi Extensions

**New characters, themes, sounds and tricks for your chibi.**

[![Catalog](https://github.com/Vasitos/chibi-extensions/actions/workflows/publish-catalog.yml/badge.svg)](https://github.com/Vasitos/chibi-extensions/releases/tag/catalog)
[![Chibi Companion](https://img.shields.io/github/v/release/Vasitos/chibi-companion?label=Chibi%20Companion&color=ef7fb0)](https://github.com/Vasitos/chibi-companion/releases/latest)

**English** · [Español](README.es.md)

[Get the app](https://github.com/Vasitos/chibi-companion/releases/latest) · [Website](https://vasitos.github.io/chibi-companion/) · [Make an extension](#make-your-own)

</div>

[Chibi Companion](https://github.com/Vasitos/chibi-companion) is a free app that puts a chibi on your desktop. This repository is its official catalog: everything here can be installed from inside the app, and anyone can add to it.

<div align="center">
<img src="assets/demos/ext-hero-en.webp" width="960" alt="Endercito, DRX Akali and Kiku arrive, Chibi Studio goes through eight themes, sound packs play, and a plugin gives Kiku a cookie">
</div>

## What's inside

| | What it does | In the catalog |
| --- | --- | --- |
| **[Characters](characters)** | Change who lives on your desktop, with her own poses, phrases and theme. | Kiku, Bengala, DRX Akali (Elite), Endercito, V1 (ULTRAKILL) |
| **[Themes](themes)** | Recolor the app, the menus and the speech bubbles. | Cozy Café, Cyberpunk Neon, Dracula Velvet, Matcha Garden, Midnight Starlight, Retro Terminal, Sakura Cream, Terminal del Infierno, Winter Frost |
| **[Sounds](sounds)** | Change the timer alarm and the alerts. | Anime Sparkle, Feria Nocturna, Lo-Fi Cozy, Music Box, Nature Zen, Retro Arcade, Sci-Fi HUD, Terminal Cyber Grind |
| **[Plugins](plugins)** | Teach your chibi to react to something new. | See below |

## Install one

<div align="center">
<img src="assets/demos/ext-install-en.webp" width="960" alt="In Chibi Studio, Kiku is downloaded from Extensions and made the main chibi, and she replaces Mochi Cat on the desktop">
</div>

1. Open **Chibi Studio**. If you don't have the app yet, [download it](https://github.com/Vasitos/chibi-companion/releases/latest).
2. Go to **Extensions** and choose a tab: **Characters**, **Themes**, **Sounds** or **Modules**. Modules are the plugins.
3. For a character, press **Download**. Then go to **Gallery** and press **Primary**.

Characters you install update themselves. In **Other version** you can go back to an older one.

## What plugins can do

<table>
<tr>
<td width="46%"><img src="assets/demos/ext-plugins.webp" alt="Four plugins in action: Kiku cheers a game, chases a cookie, shows her plant and drinks tea"></td>
<td>

- **Dev Cheerleader:** cheers you on while you code or study.
- **Espía de Chats:** gets curious when you open a chat app.
- **Focus Celebrator:** dances and gets a cookie when you finish a Pomodoro.
- **Gamer Hype:** cheers when you start a game.
- **Hydration Buddy:** reminds you to drink water every 40 minutes.
- **Kiku Jardinera:** looks after her little plant.
- **Music & Series Vibes:** comments on your music and your shows.
- **Saludos por Hora:** greets you by the time of day and on special dates.
- **Toy Party:** throws a ball for her every now and then.

</td>
</tr>
</table>

Plugins are text files, not programs. They can only use what they declare: bubbles, poses, particles, sounds, toys or menu entries. They never receive your messages, window titles or files. Espía de Chats only knows that a chat app is open.

Their phrases are in Spanish for now.

## Make your own

<div align="center">
<img src="assets/demos/ext-make-en.webp" width="960" alt="A theme is written as a small text file, checked with one command, and then used in Chibi Studio">
</div>

You don't need to know Rust or build the app. Each extension is a folder:

| To make | Folder | You need at least | Becomes |
| --- | --- | --- | --- |
| A character | `characters/<id>/` | `character.toml` and `sprites/idle.png` (512×512, transparent) | `.chibipack` |
| A theme | `themes/<id>/` | `theme.toml` | `.chibitheme` |
| A sound pack | `sounds/<id>/` | `soundpack.toml`, with notes or `.wav` files | `.chibisound` |
| A plugin | `plugins/<id>/` | `extension.toml` | `.chibiext` |

For example, this is a full plugin rule:

```toml
[[rules]]
on = "on_pomodoro_finish"
pose = "dance"
phrases = ["Done! You earned a break."]
particles = "heart"
spawn_toy = "cookie"
```

1. Fork this repository and create your folder. Copying an existing extension is the easiest way to start.
2. Check it. You only need Python 3:

   ```bash
   python3 scripts/build_catalog.py --validate
   ```

3. Try it: the command leaves your file in `dist/`. In Chibi Studio, import it with the button in **Extensions**.
4. Open a pull request. Once merged, it is published and appears in everyone's app.

If you change an extension that is already published, raise its `version`. Without that, the app does not offer the update.

## Documentation

- [Extensions guide](docs/EXTENSIONS_GUIDE.md): every field, event, pose and toy.
- [Contributing](docs/CONTRIBUTING.md): what to check before opening a pull request.
- [Architecture](docs/ARCHITECTURE.md): how the catalog reaches the app and how plugins are kept in check.
- [AGENTS.md](AGENTS.md): guide for AI coding agents.

The catalog itself is a file the app reads: [`extensions.json`](https://github.com/Vasitos/chibi-extensions/releases/download/catalog/extensions.json).

## Licenses

Each character has its own license, in the `[license]` section of its `character.toml`:

- **Kiku** and **Bengala** may only be used inside official Vasitos apps.
- **DRX Akali**, **Endercito** and **V1 (ULTRAKILL)** are fan-made, for personal, non-commercial use. They are not official Riot Games, Mojang, Microsoft, Hakita or New Blood Interactive products.

Created and maintained by **Vasitos** and **AagneyJLenis**.

<sub>In the animations, the chibis come from the app's own engine and the Chibi Studio screens are real. The desktop, the editor, the terminal and the sound waves are drawn, and waiting times are skipped.</sub>
