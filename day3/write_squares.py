from pathlib import Path
import ast

working_dir = project_dir = Path(__file__).resolve().parent

def main():
    rows: int = 5
    cols: int = 5

    with open(working_dir / 'squares_input.txt', 'r') as f:
        squares = [ast.literal_eval(line.strip()) for line in f]

    with open(working_dir / 'squares.txt', 'w+') as f:
        for square in squares:
            for i in range(rows):
                for j in range(cols):
                    if any(point[0] == i and point[1] == j for point in square):
                        f.write('#')
                    else:
                        f.write('.')
                f.write('\n')

            f.write('\n')
            f.write('\n')

if __name__ == '__main__':
    main()