"""Refresh the public measurement snapshot and copy the Space app's painted discs."""
import json
import os
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
APPS = Path(os.environ.get("EMW_APPS_DIR", ROOT.parent / "Explain my World Apps"))
ART = APPS / "apps/space/ExplainMyWorldSpace/Assets.xcassets"


def load(path):
    return json.loads((APPS / path).read_text())


def main():
    bodies = load("content/space/bodies.json")
    planets = {}
    files = {}
    for body in sorted((b for b in bodies if b["kind"] == "planet"), key=lambda b: b["orbitalOrder"]):
        key = body["id"]
        diameter = body["physical"]["diameterKm"]
        if key in planets or diameter <= 0:
            raise ValueError(f"Invalid planet {key}")
        planets[key] = {"km": diameter, "name": {l: body["title"][l] for l in ("en", "de")},
                        "source": body["sources"][0]["url"]}
        files[ROOT / f"assets/planets/{key}.png"] = (ART / f"PlanetSurface-{key}.imageset/surface.png").read_bytes()
    if len(planets) != 8:
        raise ValueError("Check the list of Solar System planets")
    catalog = load("content/comparisons/catalog.json")
    if catalog["version"] != 1:
        raise ValueError("Unsupported comparison schema")
    def measure(key, site, metric):
        return catalog["records"][key]["profiles"][site]["measurements"][metric]["m"]
    for key in ("giraffe", "northwestern-wolf", "emperor-penguin", "red-kangaroo"):
        image = catalog["records"][key]["profiles"]["animalsize"]["postures"]["default"]["image"]
        files[ROOT / f"assets/tools/{key}.webp"] = (APPS / "media/comparisons" / image).read_bytes()
    labs = {
        "giraffeHeightCm": mean(measure("giraffe", "animalsize", "totalHeightCm")),
        "topKmh": {k: catalog["records"][k]["profiles"]["animalsize"]["speed"]["topKmh"]
                   for k in ("cheetah", "greyhound")},
        "planets": planets,
        "lengthCm": {"blue-whale": mean(measure("blue-whale", "animalsize", "lengthCm")),
                     **{k: catalog["references"][k]["lengthCm"] for k in ("school-bus", "sedan")}},
        "shoulderHeightCm": {k: mean(measure(k, "dogs", "shoulderHeightCm")) for k in ("chihuahua", "beagle", "great-dane")},
        "weightKg": {k: measure(k, "animalsize", "weightKg") for k in ("tyrannosaurus-rex", "african-bush-elephant")}
    }
    files[ROOT / "_src/data/labs.json"] = (json.dumps(labs, indent=2, ensure_ascii=False) + "\n").encode()
    for path, data in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)


if __name__ == "__main__":
    main()
