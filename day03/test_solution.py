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
        for i, example in enumerate(load_testdata()["examples"]):
            with self.subTest(example=i):
                grid = [list(row) for row in example["grid"]]
                self.assertEqual(Solution(grid).part_one(), example["part_one"])

    @needs_input
    def test_part_one_real_input(self) -> None:
        self.assertEqual(
            Solution.from_file(INPUT).part_one(), load_answers()["part_one_answer"]
        )


if __name__ == "__main__":
    unittest.main()
