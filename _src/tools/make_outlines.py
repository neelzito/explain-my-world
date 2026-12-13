"""Refresh compact, area-normalised SVG art from Natural Earth map units.

Run after make_atlas.py with Shapely 2.1+ and pyproj installed. Optional local
50m and 10m GeoJSON paths avoid downloading the pinned sources. Site builds need neither.
"""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys
from urllib.request import urlopen

from pyproj import Transformer
from shapely import affinity, get_parts, set_precision, transform, union_all
from shapely.geometry import shape

DATA = Path(__file__).resolve().parents[1] / "data"
URL = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/"
       "geojson/ne_50m_admin_0_map_units.geojson")
DIGEST = "b8d421aca6e9e08e8cdf09cc26af111cc3e0deba4fe915611d58ade71e8a4db0"


def outline(parts, centre):
    # Centre a local equal-area projection on each place, including the polar
    # region and islands either side of the date line. SVG y increases downward.
    projection = f"+proj=laea +lat_0={centre['lat']} +lon_0={centre['lon']} +datum=WGS84"
    project = Transformer.from_crs("EPSG:4326", projection, always_xy=True).transform
    land = union_all([transform(part, project, interleaved=False).buffer(0) for part in parts])
    # Suppress islands below display resolution, preserving archipelagos.
    land = union_all([p for p in get_parts(land) if p.area >= land.area * .0004])
    left, bottom, right, top = land.bounds
    scale = 1000 / max(right-left, top-bottom)
    art = affinity.affine_transform(land, [scale, 0, 0, -scale, -left*scale, top*scale])
    art = set_precision(art.simplify(2.2), 1)
    if art.is_empty or not art.is_valid:
        raise ValueError(f"Invalid outline at {centre}")
    # Recompute the area after simplifying and rounding to SVG coordinates.
    paths = []
    for polygon in get_parts(art):
        for ring in [polygon.exterior, *polygon.interiors]:
            paths.append("M" + " ".join(f"{int(x)},{int(y)}" for x,y in ring.coords[:-1]) + "Z")
    return {"d": "".join(paths), "w": round(art.bounds[2]), "h": round(art.bounds[3]), "area": art.area}


def features(index, url, digest):
    raw = Path(sys.argv[index]).read_bytes() if len(sys.argv) > index else urlopen(url, timeout=45).read()
    if sha256(raw).hexdigest() != digest:
        raise ValueError("Unexpected Natural Earth version")
    return json.loads(raw)["features"]


def main():
    places = json.loads((DATA / "countries.json").read_text())
    units = defaultdict(list)
    for feature in features(1, URL, DIGEST):
        code = feature["properties"]["ISO_A2_EH"]
        code = {"TW": "CN-TW", "SJ": "NO", "AX": "FI"}.get(code, code)
        if code in places:
            units[code].append(shape(feature["geometry"]))
    # Small places (including Gibraltar, absent at 1:50m) need finer coastlines.
    fine = features(2, URL.replace("50m", "10m"), "57da82be755f4afccd8f3b14251bb2752f5df1395f47d2d86f817470c4a48862")
    small = defaultdict(list)
    for feature in fine:
        code = feature["properties"]["ISO_A2_EH"]
        if code in places and places[code]["km"] < 5000:
            small[code].append(shape(feature["geometry"]))
    units.update(small)
    if places.keys() != units.keys() or not all(units.values()):
        raise ValueError("Check Atlas and Natural Earth identifiers")
    outlines = {code: outline(units[code], place["centre"]) for code, place in places.items() if code in units}
    (DATA / "outlines.json").write_text(json.dumps(outlines, indent=2) + "\n")
    print(f"Generated {len(outlines)} outlines")


if __name__ == "__main__":
    main()
