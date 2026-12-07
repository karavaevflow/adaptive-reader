#!/usr/bin/env python3
"""Build the branded drag-to-Applications image from a verified release ZIP."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("archive", type=Path)
parser.add_argument("--output", required=True, type=Path)
args = parser.parse_args()
archive = args.archive.resolve()
output = args.output.resolve()
checksum_output = output.with_name(output.name + ".sha256")
if output.exists() or checksum_output.exists():
    raise RuntimeError("Refusing to overwrite a disk image or its checksum")
match = re.fullmatch(r"AdaptiveReader-(v\d+\.\d+\.\d+(?:-rc\.\d+)?)\.zip", archive.name)
if not match:
    raise ValueError("Expected a versioned AdaptiveReader release ZIP")
checksum = archive.with_suffix(".sha256")
if not checksum.is_file():
    raise FileNotFoundError("The ZIP checksum sidecar is required")
expected = checksum.read_text().strip().split()
if len(expected) != 2 or expected[1] != archive.name or expected[0] != hashlib.sha256(archive.read_bytes()).hexdigest():
    raise ValueError("Release ZIP checksum does not match")
root = Path(__file__).resolve().parent.parent
background = root / "scripts/dmg-background.png"
icon = root / "Sources/AdaptiveReader/Resources/AppIcon.icns"
if not background.is_file() or not icon.is_file():
    raise FileNotFoundError("The branded DMG artwork is missing")
builder = shutil.which("dmgbuild")
if builder is None:
    raise RuntimeError("Install scripts/requirements-dmg.txt in a virtual environment first")
with tempfile.TemporaryDirectory(prefix="Adaptive-DMG-") as temporary:
    work = Path(temporary)
    subprocess.run(["ditto", "-x", "-k", str(archive), str(work)], check=True)
    package = work / f"AdaptiveReader-{match[1]}"
    source_app = package / "AdaptiveReader.app"
    if not source_app.is_dir() or not (package / "BUILD.json").is_file():
        raise ValueError("Release ZIP is missing its app or build metadata")
    app = work / "Adaptive Reader.app"
    shutil.move(str(source_app), str(app))
    subprocess.run(["codesign", "--verify", "--deep", "--strict", str(app)], check=True)
    settings = {
        "title": "Adaptive Reader", "format": "UDZO", "filesystem": "HFS+",
        "icon": str(icon), "background": str(background),
        "window": {"position": {"x": 160, "y": 120}, "size": {"width": 720, "height": 480}},
        "icon-size": 112, "text-size": 14,
        "contents": [
            {"type": "file", "path": str(app), "name": "Adaptive Reader.app", "x": 184, "y": 255},
            {"type": "link", "path": "/Applications", "name": "Applications", "x": 536, "y": 255},
        ],
    }
    settings_file = work / "settings.json"
    settings_file.write_text(json.dumps(settings))
    image = work / output.name
    subprocess.run([builder, "-s", str(settings_file), "Adaptive Reader", str(image)], check=True)
    subprocess.run(["hdiutil", "verify", "-quiet", str(image)], check=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(image), str(output))
checksum_output.write_text(hashlib.sha256(output.read_bytes()).hexdigest() + "  " + output.name + "\n")
print(output)
