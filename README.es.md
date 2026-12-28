<div align="center">

<img src="assets/app-icon.png" width="96" alt="Icono de Chibi Companion">

# Chibi Extensions

**Personajes, temas, sonidos y trucos nuevos para tu chibi.**

[![Catálogo](https://github.com/Vasitos/chibi-extensions/actions/workflows/publish-catalog.yml/badge.svg)](https://github.com/Vasitos/chibi-extensions/releases/tag/catalog)
[![Chibi Companion](https://img.shields.io/github/v/release/Vasitos/chibi-companion?label=Chibi%20Companion&color=ef7fb0)](https://github.com/Vasitos/chibi-companion/releases/latest)

[English](README.md) · **Español**

[Descargar la app](https://github.com/Vasitos/chibi-companion/releases/latest) · [Página web](https://vasitos.github.io/chibi-companion/) · [Crear una extensión](#crea-la-tuya)

</div>

[Chibi Companion](https://github.com/Vasitos/chibi-companion) es una app gratuita que pone una chibi en tu escritorio. Este repositorio es su catálogo oficial: todo lo que hay aquí se instala desde la propia app, y cualquiera puede aportar.

<div align="center">
<img src="assets/demos/ext-hero-es.webp" width="960" alt="Llegan Endercito, DRX Akali y Kiku, Chibi Studio pasa por ocho temas, suenan los packs de sonidos y un plugin le da una galleta a Kiku">
</div>

## Qué hay aquí

| | Para qué sirve | En el catálogo |
| --- | --- | --- |
| **[Personajes](characters)** | Cambian quién vive en tu escritorio, con sus propias poses, frases y tema. | Kiku, Bengala, DRX Akali (Elite), Endercito, V1 (ULTRAKILL) |
| **[Temas](themes)** | Cambian los colores de la app, los menús y las burbujas. | Cozy Café, Cyberpunk Neon, Dracula Velvet, Matcha Garden, Midnight Starlight, Retro Terminal, Sakura Cream, Terminal del Infierno, Winter Frost |
| **[Sonidos](sounds)** | Cambian la alarma del reloj y los avisos. | Anime Sparkle, Feria Nocturna, Lo-Fi Cozy, Music Box, Nature Zen, Retro Arcade, Sci-Fi HUD, Terminal Cyber Grind |
| **[Plugins](plugins)** | Le enseñan a tu chibi a reaccionar a algo nuevo. | Más abajo |

## Instala una

<div align="center">
<img src="assets/demos/ext-install-es.webp" width="960" alt="En Chibi Studio, se descarga a Kiku desde Extensiones, se elige como principal y ella sustituye a Mochi Cat en el escritorio">
</div>

1. Abre **Chibi Studio**. Si aún no tienes la app, [descárgala](https://github.com/Vasitos/chibi-companion/releases/latest).
2. Entra en **Extensiones** y elige una pestaña: **Personajes**, **Temas**, **Sonidos** o **Módulos**. Los módulos son los plugins.
3. Para un personaje, pulsa **Descargar**. Después entra en **Galería** y pulsa **Principal**.

Los personajes que instalas se actualizan solos. En **Otra versión** puedes volver a una anterior.

## Qué pueden hacer los plugins

<table>
<tr>
<td width="46%"><img src="assets/demos/ext-plugins.webp" alt="Cuatro plugins en acción: Kiku anima una partida, persigue una galleta, enseña su planta y toma té"></td>
<td>

- **Dev Cheerleader:** te anima mientras programas o estudias.
- **Espía de Chats:** se pone chismosa cuando abres una app de chat.
- **Focus Celebrator:** baila y recibe una galleta cuando terminas un Pomodoro.
- **Gamer Hype:** te echa porras cuando abres un juego.
- **Hydration Buddy:** te recuerda tomar agua cada 40 minutos.
- **Kiku Jardinera:** cuida su plantita.
- **Music & Series Vibes:** comenta tu música y tus series.
- **Saludos por Hora:** te saluda según la hora y en fechas especiales.
- **Toy Party:** le lanza una pelota de vez en cuando.

</td>
</tr>
</table>

Los plugins son archivos de texto, no programas. Solo pueden usar lo que declaran: burbujas, poses, partículas, sonidos, juguetes o entradas del menú. Nunca reciben tus mensajes, los títulos de tus ventanas ni tus archivos. Espía de Chats solo sabe que hay una app de chat abierta.

## Crea la tuya

<div align="center">
<img src="assets/demos/ext-make-es.webp" width="960" alt="Un tema se escribe en un archivo de texto pequeño, se comprueba con un comando y luego se usa en Chibi Studio">
</div>

No necesitas saber Rust ni compilar la app. Cada extensión es una carpeta:

| Para crear | Carpeta | Como mínimo necesitas | Se convierte en |
| --- | --- | --- | --- |
| Un personaje | `characters/<id>/` | `character.toml` y `sprites/idle.png` (512×512, transparente) | `.chibipack` |
| Un tema | `themes/<id>/` | `theme.toml` | `.chibitheme` |
| Un pack de sonidos | `sounds/<id>/` | `soundpack.toml`, con notas o archivos `.wav` | `.chibisound` |
| Un plugin | `plugins/<id>/` | `extension.toml` | `.chibiext` |

Por ejemplo, esto es una regla completa de un plugin:

```toml
[[rules]]
on = "on_pomodoro_finish"
pose = "dance"
phrases = ["¡Listo! Te ganaste un descanso."]
particles = "heart"
spawn_toy = "cookie"
```

1. Haz un fork de este repositorio y crea tu carpeta. Lo más fácil es empezar copiando una extensión que ya exista.
2. Compruébala. Solo necesitas Python 3:

   ```bash
   python3 scripts/build_catalog.py --validate
   ```

3. Pruébala: el comando deja tu archivo en `dist/`. En Chibi Studio, impórtalo con el botón de **Extensiones**.
4. Abre un pull request. Al fusionarlo, se publica y aparece en la app de todos.

Si cambias una extensión ya publicada, sube su `version`. Sin eso, la app no ofrece la actualización.

## Documentación

Estas guías están en inglés.

- [Guía de extensiones](docs/EXTENSIONS_GUIDE.md): todos los campos, eventos, poses y juguetes.
- [Contribuir](docs/CONTRIBUTING.md): qué revisar antes de abrir un pull request.
- [Arquitectura](docs/ARCHITECTURE.md): cómo llega el catálogo a la app y cómo se controlan los plugins.
- [AGENTS.md](AGENTS.md): guía para agentes de IA.

El catálogo en sí es un archivo que lee la app: [`extensions.json`](https://github.com/Vasitos/chibi-extensions/releases/download/catalog/extensions.json).

## Licencias

Cada personaje tiene su licencia, en la sección `[license]` de su `character.toml`:

- **Kiku** y **Bengala** solo se pueden usar dentro de apps oficiales de Vasitos.
- **DRX Akali**, **Endercito** y **V1 (ULTRAKILL)** son personajes de fans, para uso personal y no comercial. No son productos oficiales de Riot Games, Mojang, Microsoft, Hakita ni New Blood Interactive.

Creado y mantenido por **Vasitos** y **AagneyJLenis**.

<sub>En las animaciones, los chibis salen del motor de la app y las pantallas de Chibi Studio son reales. El escritorio, el editor, la terminal y las ondas de sonido están dibujados, y se saltan los tiempos de espera.</sub>
