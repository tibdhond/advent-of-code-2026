from pathlib import Path

working_dir = project_dir = Path(__file__).resolve().parent

def main():
    with open(working_dir / "input.txt", 'r') as f:
        inpt = f.readline()


if __name__ == '__main__':
    main()
