from pathlib import Path
from re import I
from typing import TypedDict

working_dir = project_dir = Path(__file__).resolve().parent



class Region():
    def __init__(self):
        self.grid: list[list[str]] = []
        self.robots: list[tuple[int, int]] = []

ProcessedInput = TypedDict("ProcessedInput", {"regions": list[Region]})

def main():
    input: list[str] = read_input("input.txt")
    processed_input: ProcessedInput = pre_process(input)

    print("Part 1:", part1(processed_input))
    # print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> ProcessedInput:
    regions: list[Region] = [Region()]
    
    row: int = -1
    for line in input:
        if line == '':
            row = -1
            regions.append(Region())
            continue
        
        row += 1
        regions[-1].grid.append([])
        for col, char in enumerate(line):
            regions[-1].grid[-1].append(char)

            if char == '@':
                regions[-1].robots.append((row, col))



    result: ProcessedInput = {"regions": regions}
    return result


def part1(processed_input: ProcessedInput) -> int:
    regions: list[Region] = processed_input['regions']

    result: int = 1
    for region in regions:
        result *= sum(len(path) for path in solve_region(region))

    return result
    

def solve_region(region: Region) -> list[str]:
    path_list: list[str] = []
    grid: list[list[str]] = region.grid
    for robot in region.robots:

        # Stack contains:
        # Current row, col to evaluate
        # The current path
        # The previous node on the path (to prevent retracing steps)
        stack: list[tuple[int, int, str, tuple[int, int]]] = []

        row, col = robot
        path: str = ""
        stack.append((row, col, path, (-1, -1)))
        while grid[row][col] != 'S':
            row, col, path, prev = stack.pop()

            moves: list[tuple[str, int, int]] = get_moves(grid, (row, col), prev)

            for move in moves:
                stack.append((move[1], move[2], path+move[0], (row, col)))

        path_list.append(path)
    return path_list

# Returns list of posible moves:
# Tuple of direction (str), row, col
def get_moves(grid: list[list[str]], position: tuple[int, int], prev: tuple[int, int]) -> list[tuple[str, int, int]]:
    row, col = position
    moves: list[tuple[str, int, int]] = []

    # Lowest prio: going up
    if row-1 >= 0 and (row-1, col) != prev and grid[row-1][col] != '#':
        moves.append(('u', row-1, col))

    # Next prio: going left
    if col-1 >= 0 and (row, col-1) != prev and grid[row][col-1] != '#':
        moves.append(('l', row, col-1))

    # Next prio: going right
    if col+1 < len(grid[row]) and (row, col+1) != prev and grid[row][col+1] != '#':
        moves.append(('r', row, col+1))

    # Higest prio: going down
    if row+1 < len(grid) and (row+1, col) != prev and grid[row+1][col] != '#':
        moves.append(('d', row+1, col))

    return moves


def part2(processed_input: dict) -> any:
    pass


# First solve for optimal paths of each robot
# Until all robots are in a shelter:
# Rank all possibles moves on how many robots it moves along its optimal path
#   -> A robot that was previously moved off its optimal path, but would now be moved closer again
#   -> also gets counted (research if half points are needed for this)
#   -> moves that do not get executed should not get added to the path
# Pick the best move
def solve_region2(region: Region) -> list[int]:
    optimal_paths: list[str] = solve_region(region)

    positions: list[tuple[int, int]] = region.robots
    paths: list[str] = ["" for _ in range(len(region.robots))]
    steps: int = 0

    while any(path != optimal_paths[i] for i, path in enumerate(paths)):
        steps += 1



def get_direction_score(direction: str, optimal_paths: list[str], paths: list[str]) -> int:
    

if __name__ == '__main__':
    main()
