# Conduit contributor notes

Keep the Discord target in `patches/src/main/kotlin/app/conduit/patches/DiscordPatches.kt`, the runtime revision in `patches/src/main/resources/conduit/bootstrap.js`, and Gradle metadata aligned.

- Run `python3 scripts/build.py --check-metadata` and `python3 scripts/release_notes.py --check` before release.
- Run `node scripts/hbc/runtime_audit.cjs --built` after a successful build.
- Do not claim newer Discord support until fingerprints, module IDs, HBC contracts and device tests are ported.
- Keep `patches-list.json` and the 170-row `PATCHES.md` in sync.
- Conduit is the product name; Morphe and Discord are compatibility/platform references.
