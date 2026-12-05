from pathlib import Path
from collections import Counter

INPUT = Path(__file__).parent / "testdata/input.txt"


class Solution:
    def __init__(self, values: list[str]) -> None:
        self.most_common_list = Counter(values).most_common()

    @classmethod
    def from_file(cls, path: Path) -> "Solution":
        return cls(path.read_text().splitlines())

    def part_one(self) -> int:
        product = 1
        for value, _ in self.most_common_list[:3]:
            product *= int(value)
        return product

    def part_two(self) -> int:
        product = 1
        for value, _ in self.most_common_list[-3:]:
            product *= int(value)
        return product


if __name__ == "__main__":
    solution = Solution.from_file(INPUT)
    print(f"Part One: {solution.part_one()}")
    print(f"Part Two: {solution.part_two()}\n")
