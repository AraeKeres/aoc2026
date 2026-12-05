from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"


class Solution:
    def __init__(self, grid: list[str]) -> None:
        self.grid = grid

    @classmethod
    def from_file(cls, path: Path) -> "Solution":
        return cls(path.read_text().strip().splitlines())

    def part_one(self) -> None:
        pass

    def part_two(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution.from_file(INPUT)
    print(f"Part One: {solution.part_one()}\n")
    print(f"Part Two: {solution.part_two()}\n")
