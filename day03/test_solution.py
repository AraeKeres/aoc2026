import json
import unittest
from pathlib import Path
from solution import INPUT, Solution

DATA = Path(__file__).parent / "testdata.json"


@unittest.skipUnless(
    DATA.exists() and INPUT.exists(),
    "testdata.json or input.txt missing (see README: Test Data)",
)
class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = json.loads(DATA.read_text())

    def test_part_one_examples(self) -> None:
        for i, example in enumerate(self.data["examples"]):
            with self.subTest(example=i):
                grid = [list(row) for row in example["grid"]]
                self.assertEqual(Solution(grid).part_one(), example["part_one"])

    def test_part_one_real_input(self) -> None:
        self.assertEqual(
            Solution.from_file(INPUT).part_one(), self.data["part_one_answer"]
        )


if __name__ == "__main__":
    unittest.main()
