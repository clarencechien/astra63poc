"""Verify the released files and re-score the two recorded viewing sessions."""
import csv
from hashlib import sha256
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[1]


def main():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, path = line.split("  ", 1)
        if sha256((ROOT / path).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch: {path}")
    print("SHA-256 OK")

    timing = run_path(str(ROOT / "scene/timing.py"))
    truth = {}
    for i, track in enumerate(timing["clips"], 1):
        if len(track) != 288:
            raise ValueError(f"Invalid animation length for take {i}")
        for group in range(4):
            poses = track[group * 72 : (group + 1) * 72]
            taps = sum(a < 12 and b == 12 for a, b in zip([0] + poses, poses))
            truth[f"Take_{i:02}.mp4", group + 1] = taps

    with (ROOT / "results/counts.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    keys = [(row["video"], int(row["group"])) for row in rows]
    if len(keys) != 20 or len(truth) != 20 or set(keys) != set(truth):
        raise ValueError("Expected one row per group in all five clips")
    for key, row in zip(keys, rows):
        if int(row["expected"]) != truth[key]:
            raise ValueError(f"Animation and CSV disagree for {key}")
    for run in ("timed", "untimed"):
        errors = [k for k, row in zip(keys, rows) if int(row[run]) != truth[k]]
        failed = {name for name, _ in errors}
        print(f"{run}: {5 - len(failed)}/5 clips, {20 - len(errors)}/20 groups")
        for video, group in errors:
            print(f"  mismatch: {video}, group {group}")


if __name__ == "__main__":
    main()
