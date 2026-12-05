from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"


class Solution:
    def __init__(self, grid: list[list[str]]) -> None:
        self.grid = grid
        self.size = len(grid)

    @classmethod
    def from_file(cls, path: Path) -> "Solution":
        return cls([list(row) for row in path.read_text().strip().splitlines()])

    def _check_square(self, r: int, c: int) -> int:
        num_squares = 0
        for i in range(1, self.size):
            if not self.grid[r][(c + i) % (self.size - 1)] == "#":
                continue
            if not self.grid[(r + i) % (self.size - 1)][c] == "#":
                continue
            if not self.grid[(r + i) % (self.size - 1)][(c + i) % (self.size - 1)] == "#":
                continue
            num_squares += 1
        return num_squares


    def part_one(self) -> int:
        total_squares = 0
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c] == "#":
                    total_squares += self._check_square(r, c)
        return total_squares

    def part_two(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution.from_file(INPUT)
    print(f"Part One: {solution.part_one()}\n")
    print(f"Part Two: {solution.part_two()}\n")
