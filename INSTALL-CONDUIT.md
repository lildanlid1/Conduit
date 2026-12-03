# Install Conduit on Android

Conduit is a Morphe patch source for Discord Android `355.10 - Stable` (`355010`). Newer builds are not supported until their fingerprints and runtime contracts are ported.

## Add the source

1. Install [Morphe Manager](https://github.com/MorpheApp/morphe-manager/releases).
2. Add `https://github.com/lildanlid1/Conduit` under **Sources → + → Remote**.
3. Select the original Discord `355.10 - Stable` APKM, then choose patches and patch/install.
4. Open **Discord → Settings → Conduit** to configure features.

Custom branding can install a separate app as `com.discord.conduit`.

## Build

Requirements: Python 3.10+, Java 21 and Node.js 22+.

```bash
python3 scripts/sign_bundle.py --self-test
python3 scripts/build.py
python3 scripts/build.py --check-metadata
python3 scripts/release_notes.py --check
```

Output: `patches/build/libs/patches-1.26.0.mpp`.

## Compatibility

This source is audited against Discord `355.10 - Stable`. Some APK trackers list newer 356.x builds; those are not supported until Conduit's fingerprints, HBC contracts, module IDs and device smoke tests are updated.

`tools/conduit-server-import.mjs` remains available for existing Conduit v1 server-layout JSON files. It defaults to dry run and does not clone messages, members, webhooks or integrations.
