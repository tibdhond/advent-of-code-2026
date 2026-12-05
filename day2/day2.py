from pathlib import Path

working_dir = project_dir = Path(__file__).resolve().parent

def main():
    input = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> dict:
    processed: dict = { "pattern": "roygbv" }
    processed["program"] = input[0]

    return processed

def part1(processed_input: dict) -> any:
    program_index = 0
    pattern_index = 0
    max_len = len(processed_input["pattern"])
    counter = 0

    program_color = processed_input["program"][0]
    pattern_color = processed_input["pattern"][0]
    while program_index < len(processed_input["program"]):
        program_color = processed_input["program"][program_index]
        while True:
            counter += 1
            pattern_index += 1

            if pattern_index >= max_len:
                pattern_index = 0

            pattern_color = processed_input["pattern"][pattern_index]

            # Exit condition
            if (program_color == pattern_color):
                break

        program_index += 1
    return counter


def part2(processed_input: dict) -> any:
    instruction_count: dict = { }
    current_color: str = 'r'

    for color in processed_input["program"]:
        if color in instruction_count:
            instruction_count[color] += 1
        else:
            instruction_count[color] = 1

    total = 0
    used_colors = []
    for _ in range(len(instruction_count)):
        best_color = None
        best_value = 0
        for color in instruction_count.keys():
            if color in used_colors:
                continue

            value = calculate_color_distance(color, current_color, processed_input["pattern"])

            if value > best_value:
                best_value = value
                best_color = color

        total = total + best_value + ((instruction_count[best_color] - 1) * len(processed_input["pattern"]))
        current_color = best_color
        used_colors.append(best_color)
    return total

def calculate_color_distance(color: str, current_color: str, pattern: str):
    iterator_color = current_color
    pattern_index = pattern.index(current_color)

    if color == current_color:
        return len(pattern)

    distance = 0
    while iterator_color != color:
        pattern_index += 1
        distance += 1

        if pattern_index >= len(pattern):
            pattern_index = 0

        iterator_color = pattern[pattern_index]

    return distance

    


if __name__ == '__main__':
    main()
