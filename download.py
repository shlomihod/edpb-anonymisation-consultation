#!/usr/bin/env python3
"""Download the submissions listed in links.csv from the EDPB website.

    python3 download.py                    all 174 PDFs into submissions/
    python3 download.py --ids 1734 1839    only these
    python3 download.py --out my_folder    somewhere else

Files already there are kept, so an interrupted run can be restarted. Each file
is compared with the SHA-256 of the copy this analysis used. Needs Python 3.9+
and nothing else. The documents belong to their authors.
"""
import argparse, csv, hashlib, pathlib, sys, time, urllib.error, urllib.request

HERE = pathlib.Path(__file__).resolve().parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch(url, tries=3):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (consultation-download script)"})
    for attempt in range(1, tries + 1):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = response.read()
            if not data.startswith(b"%PDF"):
                raise ValueError("the server did not return a PDF")
            return data
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as error:
            missing = isinstance(error, urllib.error.HTTPError) and error.code in (403, 404, 410)
            if missing or attempt == tries:
                raise
            time.sleep(5 * attempt)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", default="submissions", help="target folder (default: submissions)")
    parser.add_argument("--ids", nargs="*", type=int, help="feedback numbers to download (default: all)")
    parser.add_argument("--pause", type=float, default=1.0, help="seconds between downloads (default: 1)")
    args = parser.parse_args()

    with open(HERE / "links.csv", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if args.ids:
        unknown = set(args.ids) - {int(row["id"]) for row in rows}
        if unknown:
            parser.error(f"not in links.csv: {sorted(unknown)}")
        rows = [row for row in rows if int(row["id"]) in args.ids]

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    counts = {"downloaded": 0, "already there": 0}
    changed, failed = [], []
    for number, row in enumerate(rows, 1):
        target = out / f"{int(row['id'])}.pdf"
        if target.exists():
            counts["already there"] += 1
        else:
            print(f"[{number}/{len(rows)}] {row['id']}", flush=True)
            try:
                data = fetch(row["url"])
            except Exception as error:
                failed.append((row["id"], error))
                continue
            partial = target.with_suffix(".part")
            partial.write_bytes(data)
            partial.replace(target)
            counts["downloaded"] += 1
            time.sleep(args.pause)
        if sha256(target) != row["sha256"]:
            changed.append(row["id"])

    print(", ".join(f"{value} {key}" for key, value in counts.items()), f"({out}/)")
    if changed:
        print("Different from the copy used in the analysis:", ", ".join(changed))
    for identifier, error in failed:
        print(f"Failed: {identifier}: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
