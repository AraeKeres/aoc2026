from pathlib import Path

INPUT = Path(__file__).parent / "testdata/input.txt"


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
            if r + i >= self.size or c + i >= self.size:
                continue
            if not self.grid[r][c + i] == "#":
                continue
            if not self.grid[r + i][c] == "#":
                continue
            if not self.grid[r + i][c + i] == "#":
                continue
            num_squares += 1
        return num_squares

    def part_one(self) -> int:
        total_squares = 0
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c] == "#":
                    square_count = self._check_square(r, c)
                    total_squares += square_count
        return total_squares

    def part_two(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution.from_file(INPUT)
    print(f"Part One: {solution.part_one()}\n")
    print(f"Part Two: {solution.part_two()}\n")
