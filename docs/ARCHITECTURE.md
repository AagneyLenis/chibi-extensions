# Architecture — Decoupled Catalog & Microkernel Extension Host

Chibi Companion separates **core desktop runtime** ([Vasitos/chibi-companion](https://github.com/Vasitos/chibi-companion)) from **community & official extensions** (`Vasitos/chibi-extensions`).

## 1. Cross-Repository Publishing Flow

Pushing an extension change to `main` never triggers a Rust build or a new app version:

```mermaid
flowchart LR
    A["Push to Vasitos/chibi-extensions (main)"] --> B["publish-catalog.yml (~15s)"]
    B --> C["scripts/build_catalog.py --validate"]
    C --> D["Build .chibipack / .chibitheme / .chibisound / .chibiext + SHA-256"]
    D --> E["Upsert GitHub Release: catalog (--clobber)"]
    E --> F["Chibi Studio polls extensions.json"]
    F --> G["1-click verified install, automatic update or return to an older version"]
```

### Responsibility Boundary

| Change Type | Target Repository | Build Time |
| :--- | :--- | :--- |
| New/updated character, skin, theme, sound pack, or `.chibiext` plugin | `Vasitos/chibi-extensions` | ~15 s (Python only) |
| New `PluginCapability`, `PluginEvent`, `ThemeMotif`, `ThemeIconStyle`, or `SpriteKey` | `Vasitos/chibi-companion` | Full Rust CI + SemVer release |

## 2. VS Code-Style Microkernel Plugin Pipeline (`.chibiext`)

Plugins follow a **Microkernel + Capability Sandbox** pattern implemented in `Vasitos/chibi-companion` (`src/plugin_host.rs`):

```mermaid
flowchart LR
    M["1. extension.toml\n(Contribution Points)"] --> E["2. Activation Events\n(Lazy · 0 Idle CPU)"]
    E --> H["3. PluginHost\n(Capability Sandbox)"]
    H -->|"Approved"| C["4. Companion Engine\n(CompanionModel + tiny-skia)"]
    H -->|"Undeclared capability"| X["Dropped safely"]
```

### Runtime Event Sequence

```mermaid
sequenceDiagram
    participant OS as OS Activity / Timer
    participant Core as CompanionModel
    participant Host as PluginHost (Sandbox)
    participant Ext as .chibiext Plugin

    OS->>Core: ActivityChanged(Gaming) / PomodoroFinished / Tick(clock_dt)
    Core->>Host: dispatch(PluginEvent)
    Host->>Ext: handle_event(event)
    Ext-->>Host: [Say, SetPose, SpawnParticles, PlaySound]
    Host->>Host: Filter against manifest.capabilities
    Host-->>Core: Approved PluginAction[]
    Core->>Core: Render bubble / pose / particles
```

## 3. Performance & Security Invariants

- **Zero idle overhead:** Dormant plugins consume 0 CPU; theme fonts are released from RAM immediately when switching themes; sound packs synthesize PCM16 WAV on demand.
- **In-memory verification:** Every downloaded archive is checked for path traversal (anti zip-slip), size limits, file headers, and SHA-256 before touching disk.
- **Backward compatibility:** Older Chibi Companion versions safely ignore unknown fields or extension kinds in `extensions.json`.
