from pathlib import Path
from advent_of_code_2026.day03 import AdventCode, DAY


def read_input_file(dest):
    txt = Path(dest).read_text()
    return txt


if __name__ == "__main__":
    test_input = """#######
#######
#######
#######
#######
#######
#######"""
    test_input = read_input_file(f"advent_of_code_2026/inputs/day{DAY}.txt").strip()
    xmas = AdventCode()
    result = xmas.part2(test_input)
    print(f"Complete! Result = {result}")
