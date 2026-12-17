from enum import Enum
from pathlib import Path
from queue import Queue
from typing import Set

working_dir = project_dir = Path(__file__).resolve().parent

class Direction(Enum):
    Left = "Left"
    Right = "Right"
    Up = "Up"
    Down = "Down"

direction_opposite_map: dict[Direction, Direction] = {
    Direction.Left: Direction.Right,
    Direction.Right: Direction.Left,
    Direction.Down: Direction.Up,
    Direction.Up: Direction.Down
}

direction_next_map: dict[Direction, Direction] = {
    Direction.Up: Direction.Right,
    Direction.Right: Direction.Down,
    Direction.Down: Direction.Left,
    Direction.Left: Direction.Up
}

class InvalidGridResolutionException(Exception):
    def __init__(self, message, resolved_nodes: list[str]):
        super().__init__()

        self.resolved_nodes = resolved_nodes

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> dict:
    grid: list[list[str]] = []
    obstructions: int = 0
    unknowns: int = 0
    queue: Queue[tuple[int]] = Queue()

    for i, line in enumerate(input):
        grid.append([])
        for j, char in enumerate(line):

            grid[i].append(char)
            if char == '#':
                obstructions += 1
            elif char == '.':
                unknowns += 1

            if i == 0 or j == 0 or i == len(input)-1 or j == len(line)-1:
                queue.put((i, j))

            if grid[i-1][j] != '.' and grid[i][j-1] != '.':
                queue.put((i, j))

            if char != '.':
                if j > 0 and grid[i][j-1] == '.':
                    queue.put((i, j-1))
                if i > 0 and grid[i-1][j] == '.':
                    queue.put((i-1, j))

            if queue.qsize() > 0:
                resolved_nodes: list[tuple[int]] = resolve_queue(grid, queue, len(input), len(line))
                unknowns -= len(resolved_nodes)


    return { "grid": grid, "obstructions": obstructions, "unknowns": unknowns }

def resolve_queue(grid: list[list[str]], queue: Queue, grid_size: int, line_size: int):
    resolved: list[tuple[int]] = []
    while queue.qsize() > 0:
        row, col = queue.get()

        current_char: str = grid[row][col]

        if current_char != '.':
            continue
        
        left_state: int = check_left_connection(grid, row, col)
        top_state: int = check_top_connection(grid, row, col)
        right_state: int = check_right_connection(grid, row, col, line_size)
        down_state: int = check_down_connection(grid, row, col, grid_size)
        states: list[int] = [x for x in [left_state, top_state, right_state, down_state] if x != 0]

        # Invalid state if connections (1) and walls (-1) are not balanced. Account for unknowns (0)
        if abs(sum(states)) - (4 - len(states)) >= 2:
            raise InvalidGridResolutionException('Invalid state', resolved_nodes=resolved)

        evaluated: bool = False

        # -
        if (left_state > 0 and right_state > 0) or (top_state < 0 and down_state < 0):
            grid[row][col] = '-'
            evaluated = True
        # |
        elif (top_state > 0 and down_state > 0) or (left_state < 0 and right_state < 0):
            grid[row][col] = '|'
            evaluated = True
        # F
        elif (down_state > 0 and right_state > 0) or (left_state < 0 and top_state < 0):
            grid[row][col] = 'F'
            evaluated = True
        # 7
        elif (left_state > 0 and down_state > 0) or (top_state < 0 and right_state < 0):
            grid[row][col] = '7'
            evaluated = True
        # L
        elif (top_state > 0 and right_state > 0) or (left_state < 0 and down_state < 0):
            grid[row][col] = 'L'
            evaluated = True
        # J
        elif (left_state > 0 and top_state > 0) or (down_state < 0 and right_state < 0):
            grid[row][col] = 'J'
            evaluated = True

        if evaluated:
            resolved.append((row, col))
            if col > 0 and grid[row][col-1] == '.':
                queue.put((row, col-1))
            if row > 0 and grid[row-1][col] == '.':
                queue.put((row-1, col))
            if row < len(grid)-1 and len(grid[row+1]) > col and grid[row+1][col] == '.':
                queue.put((row+1, col))
            if col < len(grid[row])-1 and grid[row][col+1] == '.':
                queue.put((row, col+1))

    return resolved

# 1 -> valid connection == F, L or -
# 0 -> unknown connection == '.' character
# -1 -> invalid connection == 7, J, | or edge
def check_left_connection(grid: list[list[str]], row: int, col: int) -> int:
    if col == 0:
        return -1

    prev_char: str = grid[row][col-1]

    if prev_char == '.':
        return 0

    if prev_char in ['F', 'L', '-']:
        return 1

    return -1

# 1 -> valid connection == F, 7 or |
# 0 -> unknown connection == '.' character
# -1 -> invalid connection == L, J, - or edge
def check_top_connection(grid: list[list[str]], row: int, col: int) -> int:
    if row == 0:
        return -1

    prev_char: str = grid[row-1][col]

    if prev_char == '.':
        return 0

    if prev_char in ['F', '7', '|']:
        return 1

    return -1

# 1 -> valid connection == 7, J,  -
# 0 -> unknown connection == '.' character or discovery edge
# -1 -> invalid connection == F, L, | or edge
def check_right_connection(grid: list[list[str]], row: int, col: int, line_size: int) -> int:
    if col == line_size - 1:
        return -1

    if col == len(grid[row])-1:
        return 0

    next_char: str = grid[row][col+1]

    if next_char == '.':
        return 0

    if next_char in ['7', 'J', '-']:
        return 1

    return -1

# 1 -> valid connection == L, J or |
# 0 -> unknown connection == '.' character or discovery edge
# -1 -> invalid connection == F, 7, - or edge
def check_down_connection(grid: list[list[str]], row: int, col: int, grid_size: int) -> int:
    if row == grid_size-1: # Size the grid will grow to
        return -1

    if row == len(grid)-1 or col >= len(grid[row+1]): # Current size of the grid
        return 0
    
    prev_char: str = grid[row+1][col]

    if prev_char == '.':
        return 0

    if prev_char in ['L', 'J', '|']:
        return 1

    return -1


def part1(processed_input: dict) -> any:
    grid: list[list[str]] = processed_input["grid"]

    with open(working_dir / "output.txt", "w+") as f:
        for line in grid:
            f.write("".join(line))
            f.write("\n")

    cost_map: dict[str, int] = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        '.': 0,
        "#": 0
    }

    cost: int = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            factor: int = 1 + i + 1000 * j
            cost += cost_map[grid[i][j]] * factor

    return cost

def part2(processed_input: dict) -> any:
    grid: list[list[str]] = processed_input["grid"]
    total_nodes: int = len(grid) * len(grid[0]) - processed_input["obstructions"]

    unknowns_filled: int = 0
    while unknowns_filled < processed_input["unknowns"]:
        unknowns_filled += fill_grid(grid, total_nodes)

        with open(working_dir / "output.txt", "w+") as f:
            for line in grid:
                f.write("".join(line))
                f.write("\n")

    return part1({"grid": grid})
           

def resolve_current_node(grid: list[list[str]], row: int, col: int, direction: Direction) -> tuple[int, int, Direction] | None:
    current_char: str = grid[row][col]
    if current_char == '.':
        return None

    if current_char == '-':
        if direction == Direction.Right:
            return (row, col + 1, Direction.Right)
        elif direction == Direction.Left:
            return (row, col - 1, Direction.Left)
        else:
            raise f"Invalid enter direction for ({row}, {col}): {direction}"
    if current_char == '|':
        if direction == Direction.Up:
            return (row-1, col, Direction.Up)
        elif direction == Direction.Down:
            return (row+1, col, Direction.Down)
        else:
            raise Exception(f"Invalid enter direction for ({row}, {col}): {direction}")
    if current_char == 'F':
        if direction == Direction.Up:
            return (row, col+1, Direction.Right)
        elif direction == Direction.Left:
            return (row+1, col, Direction.Down)
        else:
            raise Exception(f"Invalid enter direction for ({row}, {col}): {direction}")
    if current_char == '7':
        if direction == Direction.Right:
            return (row+1, col, Direction.Down)
        elif direction == Direction.Up:
            return (row, col-1, Direction.Left)
        else:
            raise Exception(f"Invalid enter direction for ({row}, {col}): {direction}")
    if current_char == 'L':
        if direction == Direction.Down:
            return (row, col+1, Direction.Right)
        elif direction == Direction.Left:
            return (row-1, col, Direction.Up)
        else:
            raise Exception(f"Invalid enter direction for ({row}, {col}): {direction}")
    if current_char == 'J':
        if direction == Direction.Right:
            return (row-1, col, Direction.Up)
        elif direction == Direction.Down:
            return (row, col-1, Direction.Left)
        else:
            raise Exception(f"Invalid enter direction for ({row}, {col}): {direction}")

def resolve_off_path(grid: list[list[str]], row: int, col: int) -> list[tuple[int]]:
    current_char: str = grid[row][col]
    return_value: list[tuple[int]]
    if current_char == '-':
        return_value = [(row-1, col), (row+1, col)]
    elif current_char == '|':
        return_value =  [(row, col-1), (row, col+1)]
    elif current_char == 'F':
        return_value =  [(row, col-1), (row-1, col)]
    elif current_char == '7':
        return_value =  [(row-1, col), (row, col+1)]
    elif current_char == 'L':
        return_value =  [(row, col-1), (row+1, col)]
    elif current_char == 'J':
        return_value =  [(row, col+1), (row+1, col)]

    return [coord for coord in return_value if coord[0] >= 0 and coord[0] < len(grid) and coord[1] >= 0 and coord[1] < len(grid[coord[0]])]


def get_possibilities(grid: list[list[str]], row: int, col: int) -> list[str]:
    top_state: int = check_top_connection(grid, row, col)
    right_state: int = check_right_connection(grid, row, col, len(grid[row]))
    down_state: int = check_down_connection(grid, row, col, len(grid))            
    left_state: int = check_left_connection(grid, row, col)

    return filter_possibilities([top_state, right_state, down_state, left_state])

# States should contain (in this order): up, right, down, left
def filter_possibilities(states: list[int]) -> list[str]:
    all_posibilities: list[str] = ["|", "-", "F", "7", "L", "J"]

    # Up
    if states[0] > 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["|", "L", "J"]]
    elif states[0] < 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["-", "F", "7"]]

    # Right
    if states[1] > 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["-", "F", "L"]]
    elif states[1] < 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["|", "7", "J"]]

    # Down
    if states[2] > 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["|", "F", "7"]]
    elif states[2] < 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["-", "L", "J"]]

    # Left
    if states[3] > 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["-", "7", "J"]]
    elif states[3] < 0:
        all_posibilities = [pos for pos in all_posibilities if pos in ["|", "F", "L"]]

    return all_posibilities

def revert_nodes(grid: list[list[str]], nodes: list[tuple[int]]):
    for node in nodes:
        grid[node[0]][node[1]] = '.'

# Returns true for loop, false when encountering a '.'
def detect_loops(grid: list[list[str]], start: tuple[int], node_count: int) -> bool:
    current_char: str = grid[start[0]][start[1]]
    if current_char == '.' or current_char == '#':
        return False

    if current_char == '|':
        direction = Direction.Down
    elif current_char == '-':
        direction = Direction.Right
    elif current_char == 'F':
        direction = Direction.Left
    elif current_char == '7':
        direction = Direction.Right
    elif current_char == 'L':
        direction = Direction.Down
    else:
        direction = Direction.Down

    row, col = start
    nodes_visited: int = 0

    while grid[row][col] != '.':
        row, col, direction = resolve_current_node(grid, row, col, direction)
        nodes_visited += 1
        if (row, col) == start:
            return nodes_visited != node_count # Don't count it as a cycle if it contains all of the nodes

    return False

# Returns the amount of unknowns filled
def fill_grid(grid: list[list[str]], node_count: int) -> int:
    row: int = 0
    col: int = 0
    target_row: int = len(grid)-1
    row_offset: int = 0
    target_col: int = len(grid[0])-1
    col_offset: int = 0
    visited_nodes: int = 0
    phase: int = 0
    unknowns_filled: int = 0 

    dy: list[int] = [0, 1, 0, -1]
    dx: list[int] = [1, 0, -1, 0]

    while visited_nodes < len(grid) * len(grid[0]):
        visited_nodes += 1

        unknowns_filled += try_solution_for_current(grid, node_count, row, col)

        # Spiral traversal code
        row += dy[phase]
        col += dx[phase]

        if col == target_col:
            phase = (phase+1)%4
            if phase == 3:
                col_offset += 1
            target_col = (col_offset) if phase == 1 else (len(grid[0])-1-col_offset)

        elif row == target_row:
            phase = (phase+1)%4
            if phase == 2:
                row_offset += 1
            target_row = (row_offset) if phase == 2 else (len(grid[0])-1-col_offset)

    return unknowns_filled

# Returns the amount of unknowns filled 
def try_solution_for_current(grid: list[list[str]], node_count: int, row: int, col: int) -> int:
    current_char: str = grid[row][col]

    if current_char != '.':
        return 0

    possibilities: list[str] = get_possibilities(grid, row, col)
    if len(possibilities) > 2: # Only bother with nodes that have 2 possibilities. nodes with 3 are too ambiguous and nodes with 1 should already have been eliminated
        return 0

    queue: Queue = Queue()

    def set_grid_node(value: str) -> list[tuple[int]]:
        grid[row][col] = value
        for coords in [(row-1, col), (row, col+1), (row+1, col), (row, col-1)]:
            if coords[0] >= 0 and coords[0] < len(grid) and coords[1] >= 0 and coords[1] < len(grid[row]) and grid[coords[0]][coords[1]] == '.':
                queue.put(coords)
        return resolve_queue(grid, queue, len(grid), len(grid[row]))

    def detect_cycles(resolved_nodes: list[tuple[int]]):
        off_paths: list[tuple[int]] = resolve_off_path(grid, row, col)
        for start_coord in off_paths:
            if detect_loops(grid, start_coord, node_count):
                raise InvalidGridResolutionException('Invalid grid resolution', resolved_nodes=resolved_nodes)
        if detect_loops(grid, (row, col), node_count):
            raise InvalidGridResolutionException('Invalid grid resolution', resolved_nodes=resolved_nodes)


    # Try first possibility
    option1Threw: bool = False
    try:
        resolved_nodes: list[tuple[int]] = set_grid_node(possibilities[0])
        detect_cycles(resolved_nodes)

        # Temporarily revert so we can attempt the second possibility
        revert_nodes(grid, resolved_nodes)

    except InvalidGridResolutionException as e:
        revert_nodes(grid, e.resolved_nodes)
        grid[row][col] = '.'
        option1Threw = True

    # Try second possibility
    option2Threw: bool = False
    try:
        resolved_nodes: list[tuple[int]] = set_grid_node(possibilities[1])
        detect_cycles(resolved_nodes)

    except InvalidGridResolutionException as e:
        revert_nodes(grid, e.resolved_nodes)
        grid[row][col] = '.'
        option2Threw = True

    if not option1Threw and not option2Threw: # Both are possible, skip because of too much ambiguity
        revert_nodes(grid, resolved_nodes)
        grid[row][col] = '.'
        return 0
    elif not option1Threw: # Option 1 was the only correct one after all. Re-apply it
        resolved_nodes: list[tuple[int]] = set_grid_node(possibilities[0])
        return len(resolved_nodes)+1
    elif not option2Threw:
        return len(resolved_nodes)+1
    

    # Both threw. Return 0
    return 0


if __name__ == '__main__':
    main()
