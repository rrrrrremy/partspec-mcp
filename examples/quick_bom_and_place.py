#!/usr/bin/env python3
"""Run PartSpec batch search, batch fetch, batch place, Markdown, and ETag checks.

Uses only the Python standard library.

Usage:
    python3 quick_bom_and_place.py --no-log
"""
import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://partspec.dev"
QUERIES = [
    {"q": "m3x10 shcs", "limit": 2, "permissive_only": True},
    {"q": "608zz bearing", "limit": 2, "permissive_only": True},
    {"q": "sk12 shaft support", "limit": 2, "permissive_only": True},
]


def request(path, method="GET", body=None, headers=None, no_log=False):
    req_headers = {"User-Agent": "partspec-example/1.1"}
    if headers:
        req_headers.update(headers)
    if no_log:
        req_headers["X-PartSpec-No-Log"] = "1"
        sep = "&" if "?" in path else "?"
        path = f"{path}{sep}log=0"
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        req_headers["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE + path, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 304:
            return 304, dict(exc.headers), b""
        raise


def pick_datum(part):
    wanted = (part.get("frame") or {}).get("mating_face")
    faces = (part.get("datums") or {}).get("mating_faces") or []
    for face in faces:
        if face.get("id") == wanted:
            return face["id"]
    if faces:
        return faces[0]["id"]
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument(
        "--no-log",
        action="store_true",
        help="send X-PartSpec-No-Log: 1 and log=0 so requests stay out of traffic metrics",
    )
    args = ap.parse_args()

    # 1. Batch search in one round trip.
    status, _, raw = request(
        "/api/parts/search/batch",
        method="POST",
        body={"queries": QUERIES},
        no_log=args.no_log,
    )
    search_batch = json.loads(raw)
    print(f"search/batch: HTTP {status}, {search_batch['count']} query results")

    part_ids = []
    for query, result in zip(QUERIES, search_batch["results"]):
        hits = result.get("parts") or []
        if not hits:
            print(f"  {query['q']}: no trusted match")
            continue
        chosen = hits[0]
        part_ids.append(chosen["part_id"])
        print(
            f"  {query['q']} -> {chosen['part_id']} "
            f"({chosen.get('verification_tier')}, {chosen.get('license')})"
        )

    if not part_ids:
        sys.exit("no parts resolved from search/batch")

    # 2. Batch fetch part summaries in one round trip.
    status, _, raw = request(
        "/api/parts/batch",
        method="POST",
        body={"ids": part_ids, "detail": "summary"},
        no_log=args.no_log,
    )
    parts_batch = json.loads(raw)
    print(f"\nparts/batch: HTTP {status}, {parts_batch['count']} parts loaded")

    # 3. Batch placement transforms in one round trip.
    placements = []
    for idx, part in enumerate(parts_batch["parts"]):
        item = {
            "part_id": part["part_id"],
            "target": {"point": [idx * 40, 0, 0], "axis": [0, 0, 1]},
            "language": "build123d",
        }
        datum = pick_datum(part)
        if datum:
            item["datum"] = datum
        placements.append(item)

    status, _, raw = request(
        "/api/place/batch",
        method="POST",
        body={"placements": placements},
        no_log=args.no_log,
    )
    place_batch = json.loads(raw)
    print(f"\nplace/batch: HTTP {status}, {place_batch['count']} placements")
    for placed in place_batch["placements"]:
        datum_id = (placed.get("datum") or {}).get("id")
        print(f"  {placed['part_id']} (datum={datum_id}): {placed.get('orientation')}")

    # 4. Compact Markdown sheet and ETag / If-None-Match check.
    sample_id = part_ids[0]
    md_path = f"/parts/{urllib.parse.quote(sample_id)}.md"
    status, headers, raw = request(md_path, no_log=args.no_log)
    first_line = raw.decode("utf-8", errors="replace").splitlines()[0] if raw else ""
    etag = headers.get("ETag") or headers.get("etag")
    print(f"\nmarkdown: HTTP {status} {md_path} ({len(raw)} bytes) | {first_line}")

    if etag:
        status_304, _, _ = request(
            md_path,
            headers={"If-None-Match": etag},
            no_log=args.no_log,
        )
        print(f"etag revalidation: HTTP {status_304} with If-None-Match={etag}")
    else:
        print("etag revalidation: skipped (no ETag header returned)")


if __name__ == "__main__":
    main()
