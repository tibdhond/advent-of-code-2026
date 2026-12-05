from pathlib import Path
from copy import deepcopy

working_dir = project_dir = Path(__file__).resolve().parent

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return f.read()

def pre_process(input: list[str]) -> dict:
    return { "trees": input.split("\n") }

def part1(processed_input: dict) -> any:
    squares: int = 0
    trees: list[str] = processed_input["trees"]
    for i in range(len(trees)-1):
        for j in range(len(trees[i])-1):
            if trees[i][j] == '#':
                distance = 0
                for k in range(j+1, len(trees[i])):
                    distance += 1

                    if trees[i][k] == '#' and check_square(trees, distance, i, j):
                        squares += 1
    return squares

# Keep Track of top left corners. If we come across a top-left corner (any '#' sign to the right of a top left corner), we attempt to complete the square
# To do this, we use the path from the top left corner to the top right corner and use this to calculate the positions of the other corners.
# Squares with coordinates out-of-bounds are dropped. Checks are performed if the 2 remaining corners actually contain a '#' sign.
# Probably some improvements for early stops possible when distance gets to large to be viable.
def part2(processed_input: dict) -> any:
    square_count: int = 0
    trees: list[str] = processed_input["trees"]
    squares: list[Square] = []
    for i in range(len(trees)):
        for j in range(len(trees[i])):
            if trees[i][j] == '#':

                for square in squares:
                    square_copy: Square = deepcopy(square)

                    if square_copy.set_top_right((i, j)):
                        if square_copy.complete_square_attempt(trees):
                            square_count += 1

                if i < len(trees)-1 and j < len(trees[i])-1:
                    new_square: Square = Square((i, j))
                    squares.append(new_square)

    return square_count

def check_square(trees: list[str], distance: int, row: int, col: int) -> bool:
    if row + distance >= len(trees):
        return False

    if col + distance >= len(trees[row+distance]):
        return False

    return trees[row+distance][col] == '#' and trees[row+distance][col+distance] == '#'

class Square():
    def __init__(self, top_left: tuple[int]):
        self.top_left: tuple[int] = top_left
        self.top_right: tuple[int] | None = None

    def complete_square_attempt(self, trees: list[str]) -> bool:
        bottom_left_coords: tuple = (self.top_left[0] + self.top_right[1] - self.top_left[1], self.top_left[1] - (self.top_right[0] - self.top_left[0]))
        bottom_right_coords: tuple = (self.top_right[0] + self.top_right[1] - self.top_left[1], self.top_right[1] - (self.top_right[0] - self.top_left[0]))

        if bottom_left_coords[0] >= len(trees) or bottom_left_coords[1] >= len(trees[bottom_left_coords[0]]) or bottom_left_coords[1] < 0:
            return False

        if bottom_right_coords[0] >= len(trees) or bottom_right_coords[1] >= len(trees[bottom_right_coords[0]]) or bottom_right_coords[1] < 0:
            return False

        # print(bottom_left_coords[0], bottom_left_coords[1], len(trees))
        if trees[bottom_left_coords[0]][bottom_left_coords[1]] == '#' and trees[bottom_right_coords[0]][bottom_right_coords[1]] == '#':
            # print(f"[{self.top_left}, {self.top_right}, {bottom_left_coords}, {bottom_right_coords}]")
            return True
        return False

    def set_top_right(self, point: tuple[int]) -> bool:
        if point[1] > self.top_left[1]:
            self.top_right = point
            return True
        return False


    def __repr__(self):
        TL: str = f"TL: ({self.top_left[0]}, {self.top_left[1]})"
        TR: str | None = f"TR: ({self.top_right[0]}, {self.top_right[1]})" if self.top_right else None

        all: str = ", ".join([part for part in [TL, TR] if part])

        return f"[{all}]"


def calc_distance(point1: tuple[int], point2: tuple[int]) -> int:
    return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])


if __name__ == '__main__':
    main()
