"""Convert nonnegative integer ages to counts by inclusive lower bounds. Null ages are counted separately, and the first bound must be zero."""
import argparse
import json
import sys
from pathlib import Path
from bisect import bisect_right


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    bounds = sorted(set(data["bounds"]))
    if bounds[0] != 0:
        raise ValueError("Start at zero")
    labels = [f"{a}-{b-1}" for a, b in zip(bounds, bounds[1:])] + [f"{bounds[-1]}+"]
    counts = dict.fromkeys(labels + ["unknown"], 0)
    for age in data["ages"]:
        if age is not None and age < 0:
            raise ValueError("Negative age")
        label = "unknown" if age is None else labels[bisect_right(bounds, age) - 1]
        counts[label] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
