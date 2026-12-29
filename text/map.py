"""Makes africa.json from our collection of Africa (outlines: Natural Earth, public domain): python3 text/map.py <pack.json>"""
import json, math, re, sys
from pathlib import Path

pack = json.loads(Path(sys.argv[1]).read_text()); french = pack["translations"]["fr"]["scenes"]["africa"]["parts"]
WEST, EAST, SOUTH, NORTH = -18.5, 52, -35.5, 38


def place(x, lat): return x, -math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


parts = []
for part in pack["scenes"][0]["parts"]:
    rings = []
    for ring in re.findall(r"M[^z]*z", part["at"].get("shape", "")):
        n = [float(v) for v in re.findall(r"-?\d*\.?\d+", ring)]; x, y = n[:2]; points = [(x, y)]
        for i in range(2, len(n) - 1, 2): x += n[i]; y += n[i + 1]; points.append((x, y))
        # The islands too far to be on the picture stay out.
        if not all(WEST - 8 < x < EAST + 8 and SOUTH < y < NORTH for x, y in points): continue
        kept = []
        for a, b in points:
            at = tuple(round(v, 1) for v in place(a, b))
            if not kept or kept[-1] != at: kept.append(at)
        if len(kept) > 3: rings.append("M" + "L".join(f"{a:g} {b:g}" for a, b in kept) + "z")
    if rings: parts.append({"id": part["id"], "en": part["name"], "fr": french.get(part["id"], {}).get("name", part["name"]), "d": "".join(rings)})
(left, top), (right, low) = place(WEST, NORTH), place(EAST, SOUTH)
Path(__file__).with_name("africa.json").write_text(json.dumps({"box": f"{left:.1f} {top:.1f} {right - left:.1f} {low - top:.1f}", "parts": parts}, ensure_ascii=False))
