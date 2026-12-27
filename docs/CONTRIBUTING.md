# Contributing to Chibi Extensions

Thank you for helping grow the Chibi Companion ecosystem!

## Checklist Before Opening a PR or Pushing

1. **Follow the folder convention:**
   - Characters → `characters/<slug>/`
   - Themes → `themes/<slug>/`
   - Sound packs → `sounds/<slug>/`
   - Plugins → `plugins/<slug>/`
2. **Use lowercase kebab-case IDs** (`a-z`, `0-9`, `-`, `_`).
3. **Bump `version` (SemVer)** whenever modifying an existing extension: installed characters update themselves to it, and users can go back to the previous versions.
4. **Declare clear licensing & minimal capabilities:**
   - Characters must include a `[license]` block.
   - Plugins must request only the `capabilities` they actually use.
   - Any bundled font must use a redistributable open license (e.g. SIL OFL) and be ≤ 2 MiB.
5. **Validate locally:**
   ```bash
   python3 scripts/build_catalog.py --validate
   ```

## When to Contribute to `Vasitos/chibi-companion` Instead

If your extension requires new runtime functionality in the Rust binary (new `PluginEvent`, `PluginCapability`, `ThemeMotif`, `ThemeIconStyle`, or `SpriteKey`), open a pull request in **[Vasitos/chibi-companion](https://github.com/Vasitos/chibi-companion)** first. Once released, set `min_app_version` in your extension manifest here.
