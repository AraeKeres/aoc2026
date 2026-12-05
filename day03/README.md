This was by far the hardest and most time consuming challenge yet. The main challenge I faced was mostly of my own making. I immedaitely jumped to trying to account for edge cases and got attached to the idea of using modulus math to wrap around the square at the edges. I was very attached to this idea for far too long before I realized the problem statement did not include wrap-arounds.

I tried to solve that by tracking which nodes we visisted. It was a long rabbit hole that ended up being entirely unneccesary.

[Day 3, Part 1 solution before putting it through Claude](https://github.com/AraeKeres/aoc2026/blob/14d23c0c8d7c06c682963545b37926318d86f268/day03/solution.py)