import json
import unittest
from pathlib import Path

from solution import INPUT, Solution

DATA = Path(__file__).parent / "testdata.json"


@unittest.skipUnless(DATA.exists() and INPUT.exists(), "testdata.json or input.txt missing")
class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = json.loads(DATA.read_text())

    def test_examples(self) -> None:
        for i, example in enumerate(self.data["examples"]):
            with self.subTest(example=i):
                solution = Solution(example["values"])
                self.assertEqual(solution.part_one(), example["part_one"])
                self.assertEqual(solution.part_two(), example["part_two"])

    def test_part_one_real_input(self) -> None:
        self.assertEqual(Solution.from_file(INPUT).part_one(), self.data["part_one_answer"])

    def test_part_two_real_input(self) -> None:
        self.assertEqual(Solution.from_file(INPUT).part_two(), self.data["part_two_answer"])