# Conduit contributor notes

The source of truth for the Discord client target is `patches/src/main/kotlin/app/conduit/patches/DiscordPatches.kt`. Keep the Kotlin target, runtime revision in `patches/src/main/resources/conduit/bootstrap.js`, Gradle version and release metadata aligned.

- Generate build outputs with `python3 scripts/build.py`.
- Validate bundle signing with `python3 scripts/sign_bundle.py --self-test`.
- Validate generated metadata with `python3 scripts/build.py --check-metadata`.
- Validate changelog format with `python3 scripts/release_notes.py --check`.
- Keep `patches-list.json` and `PATCHES.md` synchronized with all 170 patch declarations.
- Do not claim compatibility with a newer Discord APKM until fingerprints, module IDs, Hermes contracts and device tests are ported.
- Conduit is the product name. Morphe and Discord are referenced only as compatibility/platform names.
