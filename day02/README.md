Part one for this challenge didn't pose too much of a challenge. I immediately saw how I could use modulus math to "traverse" the pattern.

Part two took me some time to figure out why a simple sort didn't work. In my original solution before AI, I hardcoded character values and used them to sort:
```python
def part_two(self) -> int:
        rank = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}
        self.instructions = "".join(sorted(self.instructions, key=lambda ch: rank.get(ch, len(self.PATTERN))))
        return self.part_one()
```