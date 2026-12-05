from pathlib import Path

working_dir = project_dir = Path(__file__).resolve().parent

def main():
    processed_input: dict = pre_process("input.txt")

    print("Part 1: ", part1(processed_input))
    # print("Part 2", part2(processed_input))

def pre_process(input_file: str) -> dict:
    with open(working_dir / input_file, 'r') as f:
        pass

def part1(processed_input: dict) -> any:
    pass

def part2(processed_input: dict) -> any:
    pass


if __name__ == '__main__':
    main()
