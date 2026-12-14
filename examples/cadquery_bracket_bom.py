#!/usr/bin/env python3
"""Resolve a bracket bill of materials with POST /api/bom and print fit notes.

Usage:
    python3 cadquery_bracket_bom.py --no-log
"""
import argparse
import json
import urllib.parse
import urllib.request

BASE = "https://partspec.dev"
NEEDS = [
    "Pololu NEMA 17 bracket",
    "SK12 shaft support",
    "6806 open bearing",
    "M3x10 socket head cap screw x4",
]


def post(path, body, no_log):
    headers = {"Content-Type": "application/json", "User-Agent": "partspec-example/1.0"}
    params = {}
    if no_log:
        headers["X-PartSpec-No-Log"] = "1"
        params["log"] = "0"
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-log", action="store_true",
                    help="send X-PartSpec-No-Log: 1 and log=0")
    args = ap.parse_args()

    bom = post("/api/bom", {"needs": NEEDS}, args.no_log)
    print(f"{bom['count']} needs resolved\n")
    for need in bom["needs"]:
        part = need["part"]
        place = need["placement"]
        print(f"{need['qty']} x {need['what']}")
        print(f"  id: {part['part_id']}")
        print(f"  license: {part['license']['spdx']}")
        print(f"  placement datum: {place['datum']} at {place['origin_mm']}")
        if need.get("note"):
            print(f"  note: {need['note']}")
        print("  CadQuery hint:")
        print(f"    part = cq.importers.importStep('{part['part_id']}.envelope.step')")
        print(f"    # POST /api/place with datum '{place['datum']}' returns the matrix and code")

    print("\nFit checks")
    for fit in bom["fits"]:
        status = "ok" if fit["ok"] else "MISMATCH"
        print(f"  {status}: {fit['a_part']} ({fit['a']}) in {fit['b_part']} ({fit['b']}), "
              f"clearance {fit['clearance_mm']} mm, {fit['note']}")
    for mismatch in bom["mismatches"]:
        print("  mismatch:", json.dumps(mismatch))
    if not bom["mismatches"]:
        print("  no mismatches reported")


if __name__ == "__main__":
    main()
