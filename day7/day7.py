from enum import Enum
from pathlib import Path
import numpy as np
import scipy as scp

working_dir = project_dir = Path(__file__).resolve().parent

class InstructionOperation(Enum):
    AT = "AT"
    FROM = "FROM"
    BETWEEN  = "BETWEEN"
    

class Instruction():
    def __init__(self, instruction: str, dependencies: list[str], operation: InstructionOperation, coordinates: tuple[int] = None):
        self.instruction: str = instruction
        self.dependencies: list[str] = dependencies
        self.coordinates: tuple[int] | None = coordinates
        self.operation_type: InstructionOperation = operation

    def to_matrix_rows(self, variable_count: int, variable_map: dict[str, int]) -> tuple[np.ndarray[int]]:
        if self.operation_type == InstructionOperation.AT:
            x_formula: np.array = np.zeros(variable_count, dtype=np.float32)
            x_formula[variable_map[self.instruction]] = 1

            y_formula: np.array = np.zeros(variable_count, dtype=np.float32)
            y_formula[variable_map[self.instruction] + 1] = 1

            return (x_formula, y_formula)

        if self.operation_type == InstructionOperation.FROM:
            x_formula: np.ndarray = np.zeros(variable_count, dtype=np.float32)
            x_formula[variable_map[self.instruction]] = 1
            x_formula[variable_map[self.dependencies[0]]] = -1

            y_formula: np.ndarray = np.zeros(variable_count, dtype=np.float32)
            y_formula[variable_map[self.instruction] + 1] = 1
            y_formula[variable_map[self.dependencies[0]] + 1] = -1

            return (x_formula, y_formula)

        if self.operation_type == InstructionOperation.BETWEEN:
            x_formula: np.ndarray = np.zeros(variable_count, dtype=np.float32)
            x_formula[variable_map[self.instruction]] = -1
            x_formula[variable_map[self.dependencies[0]]] = 0.5
            x_formula[variable_map[self.dependencies[1]]] = 0.5
            
            y_formula: np.ndarray = np.zeros(variable_count, dtype=np.float32)
            y_formula[variable_map[self.instruction] + 1] = -1
            y_formula[variable_map[self.dependencies[0]] + 1] = 0.5
            y_formula[variable_map[self.dependencies[1]] + 1] = 0.5

            return (x_formula, y_formula)



def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def create_matrix(input: list[str]) -> dict:
    var_map: dict[str, int] = {}
    var_counter: int = 0
    instructions: list[Instruction] = []

    for line in input:
        [instruction, rest] = line.split(" is ")

        if instruction not in var_map:
            var_map[instruction] = var_counter
            var_counter += 2 # Variable for both x and y coordinate

        if "at" in rest:
            coordinate_str: str = rest.replace("at", "").strip()
            coordinates: tuple[int] = tuple([int(x) for x in coordinate_str.split(",")])
            instructions.append(Instruction(instruction, [], InstructionOperation.AT, coordinates))

        elif "from" in rest:
            [coordinate_str, dependency]= rest.split(" from ")
            coordinates: tuple[int] = tuple([int(x) for x in coordinate_str.split(",")])

            if dependency not in var_map:
                var_map[dependency] = var_counter
                var_counter += 2 # Variable for both x and y coordinate

            instructions.append(Instruction(instruction, [dependency], InstructionOperation.FROM, coordinates))

        else:
            dependency_string: str = rest.replace("between", "").strip()
            dependencies: list[str] = dependency_string.split(" and ")

            for dependency in dependencies:
                if dependency not in var_map:
                    var_map[dependency] = var_counter
                    var_counter += 2 # Variable for both x and y coordinate

            instructions.append(Instruction(instruction, dependencies, InstructionOperation.BETWEEN))

    pre_matrix: list[np.ndarray] = []
    pre_solution_col: list[int] = [] 
    for instruction in instructions:
        pre_matrix.extend(instruction.to_matrix_rows(var_counter, var_map))
        pre_solution_col.extend([coordinate for coordinate in instruction.coordinates] if instruction.coordinates is not None else (0, 0))

    matrix: np.ndarray[np.ndarray[np.float32]] = np.asarray(pre_matrix)
    solution_col: np.ndarray = np.asarray(pre_solution_col, dtype=np.int32)

    solution: np.ndarray[np.int32] = scp.linalg.lstsq(matrix, solution_col)[0]

    return { "solution": solution, "variable_map": var_map }

def pre_process(input: list[str]) -> dict:
    return create_matrix(input)

def part1(processed_input: dict) -> any:
    var_map: dict[str, int] = processed_input["variable_map"]
    solution: np.array[np.int32] = processed_input["solution"]
    target: str = "SHOVEL"
    

    return find(target, var_map, solution)



def part2(processed_input: dict) -> any:
    var_map: dict[str, int] = processed_input["variable_map"]
    solution: np.ndarray[np.int32] = processed_input["solution"]
    target: str = "X"

    return find(target, var_map, solution)


def find(target: str, var_map: dict[str, int], solution: np.ndarray[np.int32]) -> tuple[np.int32]:
    x: int = var_map[target]
    y: int = var_map[target] + 1

    return (int(round(solution[x])), int(round(solution[y])))

if __name__ == '__main__':
    main()
