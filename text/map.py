"""Makes europe.json from our collection of Europe (outlines: Natural Earth, public domain): python3 text/map.py <pack.json>"""
import json, math, re, sys
from pathlib import Path

pack = json.loads(Path(sys.argv[1]).read_text()); french = pack["translations"]["fr"]["scenes"]["europe"]["parts"]
WEST, EAST, SOUTH, NORTH = -24.8, 34.5, 35.2, 67; narrow = math.cos(math.radians(52))


def place(x, lat): return x * narrow, -math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))) * narrow


parts = []
for part in pack["scenes"][0]["parts"]:
    rings = []
    for ring in re.findall(r"M[^z]*z", part["at"].get("shape", "")):
        n = [float(v) for v in re.findall(r"-?\d*\.?\d+", ring)]; x, y = n[:2]; points = [(x, y)]
        for i in range(2, len(n) - 1, 2): x += n[i]; y += n[i + 1]; points.append((x, y))
        if max(p[0] for p in points) < WEST or min(p[0] for p in points) > EAST + 2 or min(p[1] for p in points) > NORTH + 1: continue
        kept = []
        for a, b in points:
            at = tuple(round(v, 1) for v in place(min(a, EAST + 8), min(b, 74)))
            if not kept or kept[-1] != at: kept.append(at)
        if len(kept) > 3: rings.append("M" + "L".join(f"{a:g} {b:g}" for a, b in kept) + "z")
    if rings: parts.append({"id": part["id"], "en": part["name"], "fr": french.get(part["id"], {}).get("name", part["name"]), "d": "".join(rings)})
(left, top), (right, low) = place(WEST, NORTH), place(EAST, SOUTH)
Path(__file__).with_name("europe.json").write_text(json.dumps({"box": f"{left:.1f} {top:.1f} {right - left:.1f} {low - top:.1f}", "parts": parts}, ensure_ascii=False))
