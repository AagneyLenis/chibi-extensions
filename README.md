# Chibi Extensions — Catálogo Oficial de Extensiones

Repositorio oficial y desacoplado de extensiones para **[Chibi Companion](https://github.com/Vasitos/chibi-companion)** (personajes `.chibipack`, temas independientes `.chibitheme`, packs de sonidos `.chibisound` y plugins `.chibiext`).

> **Aplicación principal:** [github.com/Vasitos/chibi-companion](https://github.com/Vasitos/chibi-companion)
> **Catálogo JSON en vivo:** `https://github.com/Vasitos/chibi-extensions/releases/download/catalog/extensions.json`

## Separación de responsabilidades

Este repositorio mantiene el ecosistema de extensiones **100 % separado del binario en Rust**:
- Agregar o actualizar un personaje, tema, sonido o plugin **aquí** publica el catálogo en ~15 segundos **sin compilar Rust** y **sin generar una versión nueva de Chibi Companion**.
- Los usuarios reciben las actualizaciones directamente dentro de **Chibi Studio → Extensiones**.

### ¿Cuándo una extensión requiere cambios en la app principal?
Si tu extensión necesita:
- Un nuevo **evento de activación** o **permiso/capacidad** (`PluginCapability`) que aún no existe en `src/plugin_host.rs`,
- Un nuevo **estilo de iconos vectoriales** o **motivo animado** en `src/theme.rs` / `src/studio/widgets.rs`, o
- Una nueva **pose semántica** en `src/character.rs`,

entonces primero abre el cambio en el repositorio principal: **[Vasitos/chibi-companion](https://github.com/Vasitos/chibi-companion)** y referencia aquí la versión mínima requerida (`min_app_version`).

## Estructura del repositorio

```text
chibi-extensions/
├── characters/<id>/     # Personajes descargables (.chibipack)
├── themes/<id>/         # Temas independientes (.chibitheme)
├── sounds/<id>/         # Packs de sonidos (.chibisound)
├── plugins/<id>/        # Plugins sandboxed (.chibiext)
├── scripts/
│   └── build_catalog.py # Validador y empaquetador (SHA-256 + extensions.json)
├── .github/workflows/
│   └── publish-catalog.yml
├── .agents/skills/      # Skills para agentes IA
└── AGENTS.md            # Guía para agentes IA
```

## Validación local

```bash
python3 scripts/build_catalog.py --validate
```

## Créditos y colaboradores
Creado y mantenido por **Vasitos** junto a **AagneyJLenis**.
