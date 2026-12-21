from pathlib import Path
from typing import Callable, Set, TypedDict

working_dir = project_dir = Path(__file__).resolve().parent


class Operation():
    def __init__(self, value: int, negative_acc: bool, condition_sign: str | None = None, condition_value: int | None = None):
        self.value = value
        self.negative_acc = negative_acc
        self.condition_sign = condition_sign
        self.condition_value = condition_value

    def execute(self, acc_value: int) -> int:
        working_acc: int = -acc_value if self.negative_acc else acc_value
        if self.condition_sign == '<' and acc_value >= self.condition_value:
            return acc_value
        if self.condition_sign == '>' and acc_value <= self.condition_value:
            return acc_value
        
        return self.value + working_acc

    def execute_reverse(self, value: int) -> int:
        if self.negative_acc:
            return (self.value - value)
        
        return value - self.value

    def check_sign(self, value: int) -> bool:
        if self.condition_sign is None:
            return True

        if self.condition_sign == '<':
            return value < self.condition_value
        if self.condition_sign == '>':
            return value > self.condition_value

ProcessedInput = TypedDict("ProcessedInput", {"operations": list[Operation]})

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> ProcessedInput:
    operations: list[Operation] = []

    for line in input:
        expression: str = line.split(" = ")[1]
        condition_sign: str | None = None
        condition_value: int | None = None

        if '<' in expression:
            condition_sign: str = '<'
            condition_value: int = int(expression.split(" < ")[1])
            expression = expression.split(" if ")[0]
        elif '>' in expression:
            condition_sign: str = '>'
            condition_value: int = int(expression.split(" > ")[1])
            expression = expression.split(" if ")[0]

        if " + " in expression:
            val1, val2 = expression.split(" + ")
            if val1 == "acc":
                operations.append(Operation(int(val2), False, condition_sign, condition_value))
            else:
                operations.append(Operation(int(val1), False, condition_sign, condition_value))

        else:
            val1, val2 = expression.split(" - ")
            if val1 == "acc":
                operations.append(Operation(int(-val2), False, condition_sign, condition_value))
            else:
                operations.append(Operation(int(val1), True, condition_sign, condition_value))

    return { "operations": operations }
        

def part1(processed_input: ProcessedInput) -> any:
    operations: list[Operation] = processed_input["operations"]

    return solve_with_start(2026, operations)

def solve_with_start(start: int, operations: list[Operation]) -> int:
    acc: int = start
    for operation in operations:
        acc = operation.execute(acc)
        # print(acc)

    return acc


def part2(processed_input: ProcessedInput) -> any:
    operations: list[Operation] = processed_input["operations"]
    acc_values: Set[int] = set([2026])

    # First pass
    for i, operation in enumerate(operations[::-1]):
        new_acc_values: Set[int] = set()

        for acc_value in acc_values:
            new_value: int = operation.execute_reverse(acc_value)

            if operation.condition_sign is None:
                new_acc_values.add(new_value)
                print(f"{acc_value}->{new_value}, {171-i}")
            else:
                if not operation.check_sign(acc_value):
                    new_acc_values.add(acc_value)
                if operation.check_sign(new_value):
                    print(f"{acc_value}->{new_value}, {171-i}")
                    new_acc_values.add(new_value)

        acc_values = new_acc_values
        print(acc_values)

    print(acc_values)
    return len(acc_values)




if __name__ == '__main__':
    main()
