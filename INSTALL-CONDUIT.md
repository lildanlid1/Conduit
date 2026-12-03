# Install Conduit on Android

Conduit is a Morphe-compatible patch source for Discord Android. Its current audited target is **Discord 355.10 - Stable** (`355010`).

1. Install [Morphe Manager](https://github.com/MorpheApp/morphe-manager/releases).
2. Add `https://github.com/lildanlid1/Conduit` as a remote source, or open [Add Conduit to Morphe](https://morphe.software/add-source?github=lildanlid1/Conduit&name=Conduit).
3. Select the original Discord 355.10 - Stable APKM. Do not use an already-patched APK.
4. Select the Conduit features you want and build/install the patched application.
5. Open **Discord → Settings → Conduit** to configure enabled features.

The stock Discord package is retained by default. The optional Custom branding patch creates a separate app identity.

**Compatibility:** This source does not claim support for newer Discord 356.x versions. Update the patch target only after porting bytecode fingerprints, module IDs, Hermes runtime hooks and device tests to the exact APKM.

**Build:** Java 21, Node.js 22+ and Python 3 are required. Run `python3 scripts/build.py` from the repository root. Use `python3 scripts/sign_bundle.py --self-test` and `python3 scripts/build.py --check-metadata` for validation.

The Conduit server-layout importer at `tools/conduit-server-import.mjs` remains available for existing Conduit v1 blueprints. It requires a Discord bot token, defaults to dry-run, and intentionally does not copy messages, members or memberships.

GPL-3.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
