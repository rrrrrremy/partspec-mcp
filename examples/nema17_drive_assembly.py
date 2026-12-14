#!/usr/bin/env python3
"""Lay out a NEMA 17 drive from PartSpec parts.

Fetches four parts, reads their datum names, asks POST /api/place for
placement transforms, downloads the envelope STEP files, and, when build123d
is importable, writes one combined assembly STEP file.

Usage:
    python3 nema17_drive_assembly.py --no-log --out ./out
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

BASE = "https://partspec.dev"
FIXED_IDS = ["pololu-2266-nema17-bracket", "sk12-shaft-support", "dgbb-6806-open"]
SCREW_QUERY = "m3x10 socket head cap screw"

# World targets in mm. The parts sit in a row along X. This is a layout check,
# not a mechanical joint model.
TARGETS = {
    "pololu-2266-nema17-bracket": [0, 0, 0],
    "sk12-shaft-support": [70, 0, 0],
    "dgbb-6806-open": [-70, 0, 0],
}
SCREW_TARGET = [0, 60, 0]


class Client:
    def __init__(self, no_log):
        self.no_log = no_log

    def _request(self, path, body=None, params=None):
        params = dict(params or {})
        headers = {"User-Agent": "partspec-example/1.0"}
        if self.no_log:
            params["log"] = "0"
            headers["X-PartSpec-No-Log"] = "1"
        url = BASE + path
        if params:
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers)
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.read()

    def json(self, path, body=None, params=None):
        return json.loads(self._request(path, body, params))

    def raw(self, path):
        return self._request(path)


def datum_names(part):
    return {kind: [d.get("id") for d in items] for kind, items in part["datums"].items()}


def pick_datum(part):
    """Use the datum the part names as its primary mount, else its first mating face."""
    faces = part["datums"]["mating_faces"]
    wanted = part["frame"].get("mating_face")
    for face in faces:
        if face["id"] == wanted:
            return face["id"]
    return faces[0]["id"]


def to_location(matrix):
    from build123d import Location, Plane

    x_dir = (matrix[0][0], matrix[1][0], matrix[2][0])
    z_dir = (matrix[0][2], matrix[1][2], matrix[2][2])
    origin = (matrix[0][3], matrix[1][3], matrix[2][3])
    return Location(Plane(origin=origin, x_dir=x_dir, z_dir=z_dir))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="partspec-out", help="output directory")
    ap.add_argument("--no-log", action="store_true",
                    help="send X-PartSpec-No-Log: 1 and log=0 so the request stays out of traffic metrics")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    client = Client(args.no_log)

    screw_hits = client.json("/api/parts/search",
                             params={"q": SCREW_QUERY, "permissive_only": "1"})["parts"]
    if not screw_hits:
        sys.exit("no screw found for " + SCREW_QUERY)
    screw_id = screw_hits[0]["part_id"]
    targets = dict(TARGETS)
    targets[screw_id] = SCREW_TARGET
    print("screw resolved by search:", screw_id)

    placed = []
    for part_id in FIXED_IDS + [screw_id]:
        part = client.json("/api/parts/" + part_id)
        print(f"{part_id}: {part['license']['spdx']}, datums {json.dumps(datum_names(part))}")
        datum = pick_datum(part)
        place = client.json("/api/place", body={
            "part_id": part_id,
            "datum": datum,
            "target": {"point": targets[part_id], "axis": [0, 0, 1]},
            "language": "build123d",
        })
        print(f"  placed on datum {datum} at {targets[part_id]}; world bbox {place['verify']}")
        step_path = os.path.join(args.out, part_id + ".envelope.step")
        with open(step_path, "wb") as fh:
            fh.write(client.raw(part["files"]["envelope"]["url"]))
        print(f"  wrote {step_path} ({os.path.getsize(step_path)} bytes)")
        placed.append((part_id, step_path, place["matrix"]))

    try:
        from build123d import Compound, export_step, import_step
    except ImportError:
        print("build123d is not installed. Downloaded STEP files only. "
              "Install it with: pip install build123d")
        return

    shapes = []
    for part_id, step_path, matrix in placed:
        shapes.append(to_location(matrix) * import_step(step_path))
    assembly = Compound(children=shapes, label="nema17_drive_layout")
    bb = assembly.bounding_box()
    out_path = os.path.join(args.out, "nema17_drive_assembly.step")
    export_step(assembly, out_path)
    print(f"assembly bbox min ({bb.min.X:.2f}, {bb.min.Y:.2f}, {bb.min.Z:.2f}) "
          f"max ({bb.max.X:.2f}, {bb.max.Y:.2f}, {bb.max.Z:.2f})")
    print(f"wrote {out_path} ({os.path.getsize(out_path)} bytes)")


if __name__ == "__main__":
    main()
