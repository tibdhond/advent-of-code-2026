from pathlib import Path
from typing import Callable, Set
from copy import copy

working_dir = project_dir = Path(__file__).resolve().parent
MAX_LENGTH: int = 4


class Button():
    def __init__(self, button_string: str):
        self.repr: str = button_string
        if "bksp" in button_string:
            self.op: Callable[[int], int] = self.drop
        elif "oct" in button_string:
            self.op: Callable[[int], int] = self.oct
        elif "->" in button_string:
            self.op: Callable[[int], int] = self.replace
            numbers: list[str] = button_string[1:-1].split("->")
            self.value: int = int(numbers[0])
            self.replace_value: int = int(numbers[1])
        elif "/" in button_string:
            self.op: Callable[[int], int] = self.divide
            self.value: int = int(button_string[2:-1])
        elif "*" in button_string:
            self.op: Callable[[int], int] = self.mult
            self.value: int = int(button_string[2:-1])
        else:
            self.op: Callable[[int], int] = self.append
            self.value: int = int(button_string[1:-1])

    def execute(self, value: int) -> int:
        return self.op(value)

    def append(self, value: int) -> int:
        if value == 0:
            return self.value

        new_value: str =f"{value}{self.value}"
        return int(new_value) if len(new_value) <= MAX_LENGTH else value

    def mult(self, value: int) -> int:
        new_value: int = value * self.value
        return new_value if len(f"{new_value}") <= MAX_LENGTH else value

    def divide(self, value: int) -> int:
        return value // self.value

    def replace(self, value: int) -> int:
        return int(f"{value}".replace(f"{self.value}", f"{self.replace_value}"))

    def oct(self, value: int) -> int:
        new_value: str = oct(value).replace("0o", "")
        return int(new_value) if len(new_value) <= MAX_LENGTH else value

    def drop(self, value: int) -> int:
        as_string = f"{value}"
        return int(as_string[:-1]) if len(as_string) > 1 else 0

    def __repr__(self) -> str:
        return self.repr


class NumberConnection():
    def __init__(self, number: int):
        self.number: int = number
        self.connections: list[int] = []

    def add_connection(self, number: int) -> None:
        self.connections.append(number)

    def __repr__(self) -> str:
        return f"[n°: {self.number}, con: {self.connections}]"

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> dict:
    return { "buttons": [Button(button_string) for button_string in input[0].split(" ")] }

def part1(processed_input: dict) -> any:
    seen_numbers: Set[int] = set()
    try_button(processed_input["buttons"], 0, [], seen_numbers)

    return sum(seen_numbers)


# Calculate transformations starting from every number between 0 and 9999 first, mark which numbers can be transformed into each other
# -> Remember that 19 transforms into 199, 171, 2, 1, 99, 23 using each of the operations [9], [*9], [/2], [bksp], [1->9] and [oct]
# Figure out which numbers can actually be reached in a second pass
def part2(processed_input: dict) -> any:
    buttons: list[Button] = processed_input["buttons"]

    with open(working_dir / "button_states.txt", "w+") as f:
        f.write("")

    with open(working_dir / "number_states.txt", "w+") as f:
            f.write("")

    number_connections: list[NumberConnection] = []
    for i in range(int("9" * MAX_LENGTH)+1):
        number_connection: NumberConnection = NumberConnection(i)
        number_connections.append(number_connection)

        for button in buttons:
            new_value: int = button.execute(i)

            if new_value != i:
                number_connection.add_connection(new_value)
    with open(working_dir / "number_states.txt", "a+") as f:
        for connection in number_connections:
            f.write(connection.__repr__())
            f.write("\n")

    seen_numbers: Set[int] = set()
    stack: list[int] = [0]
    total: int = 0

    while len(stack) > 0:
        current_number: int = stack.pop()

        if current_number not in seen_numbers:
            seen_numbers.add(current_number)
            total += current_number

            number_connection: NumberConnection = number_connections[current_number]
            stack.extend(number_connection.connections)

    return total



def try_button(all_buttons: list[Button], current_value: int, used_buttons: list[Button], seen_numbers: Set[int]):
    seen_numbers.add(current_value)
    if len(used_buttons) == 3:
        return

    for button in all_buttons:
        new_value: int = button.execute(current_value)
        used_buttons.append(button)
        try_button(all_buttons, new_value, used_buttons, seen_numbers)
        used_buttons.pop(-1)


if __name__ == '__main__':
    main()
