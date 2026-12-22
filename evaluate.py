"""Evaluate whether a Chunkr segment points to a labeled region."""
import argparse
import json
from pathlib import Path

from chunkr_ai.models import BoundingBox, OutputResponse


def iou(a, b):
    if min(a.width, a.height, b.width, b.height) <= 0:
        return 0.0
    width = max(0, min(a.left + a.width, b.left + b.width) - max(a.left, b.left))
    height = max(0, min(a.top + a.height, b.top + b.height) - max(a.top, b.top))
    area = width * height
    return area / (a.width * a.height + b.width * b.height - area)


def evaluate(output, cases):
    segments = {s.segment_id: s for c in output.chunks for s in c.segments}
    results = []
    for case in cases:
        segment = segments.get(case["segment_id"])
        expected = BoundingBox.model_validate(case["bbox"])
        score = 0.0
        if segment is None:
            result = "missing_segment"
        elif segment.page_number != case["page_number"]:
            result = "wrong_page"
        else:
            score = iou(segment.bbox, expected)
            result = "pass" if score >= 0.5 else "wrong_region"
        results.append({"segment_id": case["segment_id"], "result": result, "iou": score})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("cases", type=Path)
    args = parser.parse_args()
    raw = json.loads(args.output.read_text(encoding="utf-8"))
    output = OutputResponse.model_validate(raw.get("output", raw))
    results = evaluate(output, json.loads(args.cases.read_text(encoding="utf-8")))
    print(json.dumps(results, indent=2))
    if not results or any(r["result"] != "pass" for r in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
