import json
import unittest
from pathlib import Path

from solution import INPUT, Solution

EXAMPLES = Path(__file__).parent / "testdata/examples.json"
ANSWERS = Path(__file__).parent / "testdata/answers.json"

needs_data = unittest.skipUnless(
    EXAMPLES.exists(), "testdata.json missing (see README: Examples)"
)

needs_input = unittest.skipUnless(
    INPUT.exists() and ANSWERS.exists,
    "input.txt missing or answers.json missing (see README: Input)",
)


def load_testdata() -> dict:
    return json.loads(EXAMPLES.read_text())


def load_answers() -> dict:
    return json.loads(ANSWERS.read_text())


class TestSolution(unittest.TestCase):
    @needs_data
    def test_part_one_examples(self) -> None:
        for program, expected in load_testdata()["part_one_examples"].items():
            with self.subTest(program=program):
                self.assertEqual(Solution(program).part_one(), expected)

    @needs_data
    def test_part_two_examples(self) -> None:
        for program, expected in load_testdata()["part_two_examples"].items():
            with self.subTest(program=program):
                self.assertEqual(Solution(program).part_two(), expected)

    @needs_input
    def test_part_one_real_input(self) -> None:
        self.assertEqual(
            Solution.from_file(INPUT).part_one(), load_answers()["part_one_answer"]
        )

    @needs_input
    def test_part_two_real_input(self) -> None:
        self.assertEqual(
            Solution.from_file(INPUT).part_two(), load_answers()["part_two_answer"]
        )

    def test_part_two_does_not_change_part_one(self) -> None:
        solution = Solution("rybryb")
        before = solution.part_one()
        solution.part_two()
        self.assertEqual(solution.part_one(), before)


if __name__ == "__main__":
    unittest.main()
