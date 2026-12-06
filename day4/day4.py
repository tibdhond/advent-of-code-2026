from pathlib import Path

working_dir = project_dir = Path(__file__).resolve().parent

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    # print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> dict:
    return { "codes": input }

def part1(processed_input: dict) -> any:
    instructions: int = 0

    for code in processed_input["codes"]:
        print(code)
        pattern: list[str] = [code[0]]

        pattern_index: int = 0
        for i in range(len(code)):

            if pattern[pattern_index] == code[i]:
                if len(pattern) > 1:
                    pattern_index += 1
                    if pattern_index >= len(pattern):
                        pattern_index = 0
                continue

            if pattern[pattern_index] == '?' and len(pattern) > 1:
                pattern[pattern_index] = code[i]
                    
                if len(pattern) > 1:
                    pattern_index += 1
                    if pattern_index >= len(pattern):
                        pattern_index = 0
                continue

            pattern.append(code[i])

        print(pattern)
        instructions += len(pattern)
    return instructions


def part2(processed_input: dict) -> any:
    pass


if __name__ == '__main__':
    main()
