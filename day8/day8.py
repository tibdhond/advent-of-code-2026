import enum
import math
from pathlib import Path

working_dir = project_dir = Path(__file__).resolve().parent
control_string = "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> dict:
    result: dict[str, str | int] = {}
    for line in input:
        [key, value] = line.split(': ')
        if "Seed" in key:
            result["seed"] = value
        elif "start" in key:
            result["start"] = int(value)
        else:
            result["length"] = int(value)
    return result


def part1(processed_input: dict[str, str | int]) -> any:
    seed: str = processed_input["seed"]
    start: int = processed_input["start"]-1
    length: int = processed_input["length"]

    crypt: list[str] = list(seed)

    i: int = 0
    while len(crypt) < start + length:
        crypt.extend(crypt[2*i:(i-1 if i > 0 else None):-1])
        i += 1

    return "".join(crypt[start:start+length])

def part2(processed_input: dict) -> any:
    seed: str = processed_input["seed"]
    start: int = processed_input['start'] + 100000000000000
    length: int = processed_input["length"]

    return backwards_find(seed, start, length)

def backwards_find(seed: str, start: int, length: int) -> str:
    crypt: list[str] = []
    for i in range(start, start+length):
        crypt.append(seed[get_prev_step_index(i, len(seed))-1])

    return "".join(crypt)

def get_prev_step_index(index: int, seed_length: int) -> int:
    if index <= seed_length:
        return index

    working_index: int = index - seed_length
    step: int = triangular_fit(working_index)
    step_index: int = step - (triangular_number(step) - working_index)

    return get_prev_step_index(step + (step - step_index), seed_length)


# Calculate the amount of times a cumulative sum fits into n
# E.g. input: 7
# -> 1 + 2 + 3 + 4 = 7 -> 4 summations
def triangular_fit(n: int) -> int:
    return int((math.sqrt(8*n - 7) - 1) // 2 + 1)

def triangular_number(n: int) -> int:
    return (n * (n + 1)) // 2


if __name__ == '__main__':
    main()
