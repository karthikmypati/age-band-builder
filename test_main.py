import json
import unittest
from pathlib import Path

from main import analyze


class AnalysisTest(unittest.TestCase):
    def check_result(self, data, expected):
        result = json.loads(json.dumps(analyze(data), allow_nan=False))
        self.assertEqual(result, expected)

    def test_documented_example(self):
        example = Path(__file__).with_name("example.json").read_text(encoding="utf-8")
        self.check_result(json.loads(example), {'0-17': 1, '18-64': 2, '65+': 1, 'unknown': 1})

    def test_second_case(self):
        self.check_result({'bounds': [0], 'ages': [0, 3]}, {'0+': 2, 'unknown': 0})


if __name__ == "__main__":
    unittest.main()
