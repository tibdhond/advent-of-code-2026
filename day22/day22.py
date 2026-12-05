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
    pass

def part1(processed_input: dict) -> any:
    pass

def part2(processed_input: dict) -> any:
    pass


if __name__ == '__main__':
    main()
