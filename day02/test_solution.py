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
    
    def test_part_one_examples(self) -> None:
        for program, expected in self.data["part_one_examples"].items():
            with self.subTest(program=program):
                self.assertEqual(Solution(program).part_one(), expected)

    def test_part_two_examples(self) -> None:
        for program, expected in self.data["part_two_examples"].items():
            with self.subTest(program=program):
                self.assertEqual(Solution(program).part_two(), expected)

    def test_part_one_real_input(self) -> None:
        self.assertEqual(Solution.from_file(INPUT).part_one(), self.data["part_one_answer"])

    def test_part_two_real_input(self) -> None:
        self.assertEqual(Solution.from_file(INPUT).part_two(), self.data["part_two_answer"])

    def test_part_two_does_not_change_part_one(self) -> None:
        solution = Solution("rybryb")
        before = solution.part_one()
        solution.part_two()
        self.assertEqual(solution.part_one(), before)


if __name__ == "__main__":
    unittest.main()
