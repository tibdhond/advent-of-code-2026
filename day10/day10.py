from operator import add
from pathlib import Path
import heapq
from re import I
from typing import TypedDict
from math import inf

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
    print("Part 2:", part2(processed_input))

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
    regions: list[Region] = processed_input['regions']

    result: int = 1
    for region in regions:
        result *= solve_region2(region)

    return result


# First solve for optimal paths of each robot
# Until all robots are in a shelter:
# Rank all possibles moves on how many robots it moves along its optimal path
#   -> A robot that was previously moved off its optimal path, but would now be moved closer again
#   -> also gets counted (research if half points are needed for this)
#   -> moves that do not get executed should not get added to the path
# Pick the best move
def solve_region2(region: Region) -> int:
    grid: list[list[str]] = region.grid
    optimal_paths: list[str] = solve_region(region)
    # print(optimal_paths)

    positions: list[tuple[int, int]] = region.robots
    paths: list[str] = [path for path in optimal_paths]
    taken_path: str = ""
    queue: list[tuple[int, list[tuple[int, int]], list[str]]] = []
    
    best_g: dict[str, int] = {positions_to_str(positions): 0}

    heapq.heappush(queue, (heuristic(optimal_paths), '', positions, optimal_paths))

    while len(queue) > 0:
        priority, taken_path, positions, paths = heapq.heappop(queue)

        if all(len(path) == 0 for path in paths):
            # print(len(taken_path), taken_path)
            return len(taken_path)

        if len(taken_path) > best_g.get(positions_to_str(positions), inf):
            continue

        directions: list = ['d', 'r', 'l', 'u']

        for direction in directions:
            new_positions = [apply_direction_to_pos(grid, direction, pos) for pos in positions]
            new_paths = [apply_direction_to_path(direction, path, old_pos, new_pos) for path, old_pos, new_pos in zip(paths, positions, new_positions)]
            
            # if not new_state in seen_states:
            new_state: str = positions_to_str(new_positions)
            new_g: int = len(taken_path)+1
            if new_g < best_g.get(new_state, inf):
                best_g[new_state] = new_g
                heapq.heappush(queue, (new_g + heuristic(paths), taken_path+direction, new_positions, new_paths))

                # seen_states.add(new_state)

    return len(taken_path)

def heuristic(paths: list[str]) -> int:
    return max(len(path) for path in paths)

def apply_direction_to_pos(grid: list[list[str]], direction: str, pos: tuple[int, int]) -> tuple[int, int]:
    new_pos: tuple[int, int] = tuple(map(add, pos, direction_to_coord_mutation(direction)))

    if grid[new_pos[0]][new_pos[1]] == '#':
        return pos
    return new_pos

def apply_direction_to_path(direction: str, path: str, old_pos: tuple[int, int], new_pos: tuple[int, int]) -> str:
    if len(path) > 0 and direction == path[0]:
        return path[1:]

    if old_pos == new_pos:
        return path
    
    return get_opposite_direction(direction) + path


def direction_to_coord_mutation(direction: str) -> tuple[int, int]:
    mutation_map: dict[str, tuple[int, int]] = {
        'u': (-1, 0),
        'd': (1, 0),
        'l': (0, -1),
        'r': (0, 1)
    }

    return mutation_map[direction]


def get_opposite_direction(direction: str) -> str:
    opposite_map: dict[str, str] = { 
        'u': 'd',
        'd': 'u',
        'l': 'r',
        'r': 'l'
    }

    return opposite_map[direction]

def positions_to_str(positions: list[tuple[int, int]]):
    return "".join([f"{position}" for position in positions])


if __name__ == '__main__':
    main()
