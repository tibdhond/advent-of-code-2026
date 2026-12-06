from pathlib import Path

working_dir = project_dir = Path(__file__).resolve().parent

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> dict:
    return { "codes": input }

def part1(processed_input: dict) -> any:
    instructions: int = 0

    for code in processed_input["codes"]:
        pattern_size: int = get_shortest_pattern(code)

        instructions += pattern_size
    return instructions


def part2(processed_input: dict) -> any:
    codes = processed_input["codes"]

    code: str = "".join(codes)

    return get_shortest_pattern(code)


def get_shortest_pattern(code: str) -> int:
    found: bool = False
    pattern_size: int = 1

    while not found:
        pattern: list[str | None] = [None for _ in range(pattern_size)]
        pattern_index: int = 0
        found = True

        for i in range(len(code)):
            if code[i] != '?':
                if pattern[pattern_index] is None:
                    pattern[pattern_index] = code[i]
                elif pattern[pattern_index] != code[i]:
                    pattern_size += 1
                    found = False
                    break

            pattern_index += 1
            if pattern_index >= len(pattern):
                pattern_index = 0

    return pattern_size

if __name__ == '__main__':
    main()
