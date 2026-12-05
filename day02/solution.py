from pathlib import Path

INPUT = Path(__file__).parent / "testdata/input.txt"


class Solution:
    PATTERN = "roygbv"

    def __init__(self, instructions: str) -> None:
        self.instructions = instructions.strip()

    @classmethod
    def from_file(cls, path: Path) -> "Solution":
        return cls(path.read_text())

    @classmethod
    def _distance(cls, instructions: str | list[str]) -> int:
        size = len(cls.PATTERN)
        current = 0
        total = 0
        for c in instructions:
            target = cls.PATTERN.index(c)
            total += (target - current) % size or size
            current = target
        return total

    def part_one(self) -> int:
        return self._distance(self.instructions)

    def part_two(self) -> int:
        size = len(self.PATTERN)
        ordered = sorted(
            self.instructions, key=lambda ch: -self.PATTERN.index(ch) % size
        )
        return self._distance(ordered)


if __name__ == "__main__":
    solution = Solution.from_file(INPUT)
    print(f"Part One: {solution.part_one()}")
    print(f"Part Two: {solution.part_two()}\n")
