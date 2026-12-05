from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"


class Solution:
    def __init__(self, grid: list[list[str]]) -> None:
        self.grid = grid
        self.size = len(grid)

    @classmethod
    def from_file(cls, path: Path) -> "Solution":
        return cls([list(row) for row in path.read_text().strip().splitlines()])

    def _check_square(self, r: int, c: int, visited: set) -> tuple[int, set[tuple[int, int]]]:
        num_squares = 0
        for i in range(1, self.size):
            if r + i >= self.size or c + i >= self.size:
                continue

            if (r, c) in visited:
                return 0, visited
            
            if not self.grid[r][c + i] == "#":
                continue
            if not self.grid[r + i][c] == "#":
                continue
            if not self.grid[r + i][c + i] == "#":
                continue
            num_squares += 1
            visited.update([
                (r, c),
                (r, (c + i) % self.size),
                ((r + i) % self.size, c),
                ((r + i) % self.size , (c + i) % self.size),
            ])
        return num_squares, visited


    def part_one(self) -> int:
        total_squares = 0
        visited = set() # {(0, 0), (0, 4), (4, 0), (4, 4)}
        for r in range(self.size):
            for c in range(self.size):
                if (r, c) in visited:
                    continue

                if self.grid[r][c] == "#":
                    square_count, newly_visited = self._check_square(r, c, visited)
                    total_squares += square_count
                    visited = visited | newly_visited
                    #print(visited)
        return total_squares

    def part_two(self) -> None:
        pass


if __name__ == "__main__":
    solution = Solution.from_file(INPUT)
    print(f"Part One: {solution.part_one()}\n")
    print(f"Part Two: {solution.part_two()}\n")
