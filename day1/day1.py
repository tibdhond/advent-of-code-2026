from enum import Enum
from pathlib import Path
from functools import reduce
import operator
from typing import Callable

working_dir = project_dir = Path(__file__).resolve().parent

class SortMode(Enum):
    HIGH = "high"
    LOW = "low"

def main():
    processed_input: dict = pre_process("input.txt")

    print("Part 1: ", part1(processed_input))
    print("Part 2: ", part2(processed_input))

def pre_process(input_file: str) -> dict:
    with open(working_dir / input_file, 'r') as f:
                id_count: dict = {}
        
                for line in f:
                    inpt: str  = line.rstrip()
                    if not inpt in id_count:
                        id_count[inpt] = 0
                    
                    id_count[inpt] += 1
    return id_count

def part1(id_count: dict):
    highest: list[tuple[str, int]] = []
    for (id, count) in id_count.items():
        if len(highest) == 0:
            highest.append((id, count))
        else:
            insert_sorted(highest, (id, count), SortMode.HIGH)

    mult = reduce(multiply, highest, 1)

    return mult

def part2(id_count: dict):
    lowest: list[tuple[str, int]] = []
    for (id, count) in id_count.items():
        if len(lowest) == 0:
            lowest.append((id, count))
        else:
            insert_sorted(lowest, (id, count), SortMode.LOW)

    mult = reduce(multiply, lowest, 1)

    return mult


def insert_sorted(sorted: list[str, int], item: tuple[str, int], mode: SortMode):
    index = len(sorted)-1
    check_function: Callable[[int], bool] = (lambda index: item[1] > sorted[index][1]) if mode == SortMode.HIGH else (lambda index: item[1] < sorted[index][1])
    reverse_check: Callable[[int], bool] = (lambda index: item[1] <= sorted[index][1]) if mode == SortMode.HIGH else (lambda index: item[1] >= sorted[index][1])

    while check_function(index) and index != -1:
        index -= 1

    if index == len(sorted)-1 and len(sorted) >= 3:
        if reverse_check(index):
            return

    sorted.insert(index+1, item)

    if (len(sorted) > 3):
        sorted.pop(-1)

def multiply(combinator, curr):
    return int(curr[0]) * combinator

if __name__ == '__main__':
    main()
