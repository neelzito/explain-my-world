"""Refresh licensed website derivatives from the sibling apps checkout with ImageMagick."""
import os
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[2]
source = Path(os.environ.get("EMW_APPS_DIR", root.parent / "Explain my World Apps"))
output = root / "assets/worlds"
output.mkdir(exist_ok=True)

def export(path, name, widths, quality=85):
    for width in widths:
        subprocess.run(["magick", path, "-colorspace", "sRGB", "-strip", "-resize", f"{width}x",
                        "-quality", str(quality), output / f"{name}-{width}.webp"], check=True)

for app in ("atlas", "space", "constellations"):
    icon = next(source.glob(f"apps/{app}/*/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png"))
    export(icon, app, [160, 480, 960], 89)

for app, folder, feature in [("atlas", "appstore", "animal-scale"), ("space", "appstore-space", "planet-card")]:
    base = source / "marketing" / folder / "ipad-13"
    for shot in sorted(base.glob("0*.png")):
        export(shot, app + "-" + shot.name[1], [400, 1200], 88)
    export(base / "raw" / (feature + ".png"), feature, [560, 1200], 90)
export(source / "media/atlas/visuals/jp-mount-fuji.jpg", "fuji", [480, 960])
export(source / "media/atlas/cutouts/blue-whale.webp", "whale", [600])
