"""Read-only render sequence checker."""
import argparse
from itertools import groupby
from pathlib import Path
import re


def ranges(numbers):
    parts = []
    for _, group in groupby(enumerate(numbers), lambda pair: pair[1] - pair[0]):
        values = [v for _, v in group]
        parts.append(str(values[0]) if len(values) == 1 else f"{values[0]}-{values[-1]}")
    return ",".join(parts) or "none"


def check(folder, pattern, start, end):
    if start < 0 or start > end:
        raise ValueError("Use a nonnegative start and an end at least as large.")
    if not re.fullmatch(r"[^#/\\]*#+[^#/\\]*", pattern):
        raise ValueError("Use one run of # characters in a filename, e.g. shot_####.exr")
    digits = pattern.count("#")
    prefix, suffix = pattern.split("#" * digits)
    missing, empty = [], []
    for i in range(start, end + 1):
        path = folder / f"{prefix}{i:0{digits}d}{suffix}"
        try:
            size = path.stat().st_size
        except FileNotFoundError:
            missing.append(i)
            continue
        if not path.is_file():
            missing.append(i)
        elif size == 0:
            empty.append(i)
    return missing, empty


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("pattern", help="Example: shot_####.png")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("Select an existing folder.")
    try:
        missing, empty = check(args.folder, args.pattern, args.start, args.end)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("Missing:", ranges(missing))
    print("Empty:", ranges(empty))
    print("Re-render:", ranges(sorted(missing + empty)))
    return int(bool(missing or empty))


if __name__ == "__main__":
    raise SystemExit(main())
