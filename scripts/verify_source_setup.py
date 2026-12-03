#!/usr/bin/env python3
"""Validate Conduit Morphe source metadata and the 170-patch registry."""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[1]
props = dict(line.split('=', 1) for line in (ROOT / 'gradle.properties').read_text().splitlines() if '=' in line)
props = {k.strip(): v.strip() for k, v in props.items()}
manifest = json.loads((ROOT / 'patches-bundle.json').read_text())
patches = json.loads((ROOT / 'patches-list.json').read_text())
assert props['releaseTag'] == 'v' + props['version']
assert props['releaseAsset'] == 'patches-' + props['version'] + '.mpp'
assert manifest['version'] == props['version'] == patches['version']
assert len(patches['patches']) == 170
assert (ROOT / 'patches/src/main/kotlin/app/conduit/patches/DiscordPatches.kt').is_file()
print('Conduit source configuration valid (170 patches)')
