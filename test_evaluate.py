import json
import unittest
from pathlib import Path

from chunkr_ai.models import BoundingBox, OutputResponse
from evaluate import evaluate, iou


class CitationTests(unittest.TestCase):
    def test_fixture(self):
        folder = Path(__file__).parent
        output = OutputResponse.model_validate_json((folder / "output.json").read_text())
        cases = json.loads((folder / "cases.json").read_text())
        self.assertEqual([r["result"] for r in evaluate(output, cases)],
                         ["pass", "wrong_region", "wrong_page", "missing_segment"])

    def test_threshold(self):
        a = BoundingBox(left=0, top=0, width=30, height=10)
        b = BoundingBox(left=10, top=0, width=30, height=10)
        self.assertEqual(iou(a, b), 0.5)

    def test_zero_area(self):
        a = BoundingBox(left=0, top=0, width=0, height=10)
        self.assertEqual(iou(a, a), 0.0)
