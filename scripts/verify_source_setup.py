#!/usr/bin/env python3
"""Validate Conduit's source metadata and generated feature registry."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
REPO = "lildanlid1/Conduit"
LINK = f"https://morphe.software/add-source?github={REPO}&name=Conduit"
README = (ROOT / "README.md").read_text(encoding="utf-8")
props = dict(line.split("=", 1) for line in (ROOT / "gradle.properties").read_text().splitlines()
             if "=" in line and not line.lstrip().startswith("#"))
props = {k.strip(): v.strip() for k, v in props.items()}
manifest = json.loads((ROOT / "patches-bundle.json").read_text())
patches = json.loads((ROOT / "patches-list.json").read_text())
assert props["version"] == "1.26.0"
assert props["releaseTag"] == f"v{props['version']}"
assert props["releaseAsset"] == f"patches-{props['version']}.mpp"
assert LINK in README
assert manifest["version"] == patches["version"] == props["version"]
assert len(patches["patches"]) == 170
assert "355.10 - Stable" in README
assert (ROOT / "patches/src/main/kotlin/app/conduit/patches/DiscordPatches.kt").is_file()
assert (ROOT / "patches/src/main/resources/conduit/bootstrap.js").is_file()
print("Conduit source metadata valid: 170 patches, Discord 355.10 - Stable")
