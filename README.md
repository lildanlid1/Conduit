# Conduit

**170 offline-first patches and quality-of-life features for Discord on Android.** Conduit is a Morphe-compatible patch source with local-first customization, privacy controls, messaging tools, server utilities, voice features and appearance options.

[Add Conduit to Morphe](https://morphe.software/add-source?github=lildanlid1/Conduit&name=Conduit) · [Browse All 170 Patches](PATCHES.md) · [Downloads](https://github.com/lildanlid1/Conduit/releases) · [Changelog](CHANGELOG.md)

![Morphe Patches](https://img.shields.io/badge/Morphe%20Patches-170-5865F2)

## Supported Discord version

Conduit is audited for **Discord 355.10 - Stable** (version code **355010**). Some third-party APK trackers may show newer releases, but newer clients are not supported until their bytecode fingerprints, module mappings, Hermes runtime contracts and device tests have been updated.

## Install

1. Install [Morphe Manager](https://github.com/MorpheApp/morphe-manager/releases).
2. Add `https://github.com/lildanlid1/Conduit` as a source, or use **Add Conduit to Morphe** above.
3. Select the original Discord **355.10 - Stable** APKM. Do not patch an already-patched APK.
4. Select the features you want, then patch and install.
5. Open **Discord → Settings → Conduit** to configure enabled features.

The default app identity remains Discord. The optional **Custom branding** patch can install a separate Conduit-branded package.

## Feature catalogue

The full registry contains **170 selectable patches**, grouped by category in [PATCHES.md](PATCHES.md). It includes:

- **Chat and messages:** deleted-message history, bulk actions, drafts, translation, message export, composer controls, filters, unread tools and message gestures.
- **Servers and profiles:** server information, local server edits, hidden-channel utilities, role and permission viewers, profile tools, account switcher and activity alerts.
- **Appearance:** themes, wallpapers, icon packs, app icons, device fonts and emoji, layout changes, custom colors and animation settings.
- **Voice and media:** background playback, voice-message downloads, audio controls, upload compression, streaming options and media helpers.
- **Privacy and safety:** analytics and telemetry controls, local-only message tools, link warnings, tracking protections and diagnostics.
- **Core tools:** Conduit Hub, presets, add-ons, Rich Presence Studio, Quest Studio, badge tools, backup/restore and performance controls.

Some features change client-visible state or automate account actions. Review each patch description and its in-app warning before enabling account-risk features. Do not enable a feature whose behavior you do not understand.

## Patch tiers and verification

The current registry includes **All remaining 157 patches** in the safe tier. The other 13 entries are explicitly marked account-risk or client-only in their descriptions. Review each patch's warning before enabling it.

The release validation checks the bundle with Morphe CLI (all 170 patches), verifies DEX linkage, and runs the feature tests. When an original APK is not supplied, the APK ABI check is skipped rather than guessed.

The generated [table of all 170 patches](PATCHES.md) is the source of truth for feature names, descriptions, categories and default states.

## Build from source

Requirements: Python 3, Java 21 and Node.js 22 or newer.

```bash
python3 scripts/sign_bundle.py --self-test
python3 scripts/build.py
python3 scripts/build.py --check-metadata
python3 scripts/release_notes.py --check
```

The generated Morphe patch bundle is written to `patches/build/libs/`.

## Credits and licence

Conduit incorporates GPL-3.0-compatible patch work and community feature ideas. Original notices and attribution details are retained in [NOTICE](NOTICE). The repository is licensed under [GPL-3.0](LICENSE).
