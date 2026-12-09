from pathlib import Path
from typing import Set
from queue import Queue

working_dir = project_dir = Path(__file__).resolve().parent

class Connection():
    def __init__(self, id: int):
        self.id = id
        self.connections: Set[int] = set()
        self.coordinates: tuple[int] = None

def main():
    input: list[str] = read_input("input.txt")
    processed_input: dict = pre_process(input)

    print("Part 1:", part1(processed_input))
    print("Part 2:", part2(processed_input))

def read_input(input_file: str) -> list[str]:
    with open(working_dir / input_file, 'r') as f:
        return [line.strip() for line in f]

def pre_process(input: list[str]) -> dict:
    connections: dict[int, Connection] = {}
    for connection_string in input:
        [left_connection_str, right_connections_str] = connection_string.split('-')
        left_connection: int = int(left_connection_str)

        if left_connection not in connections:
            connections[left_connection] = Connection(left_connection)

        left_connection_ref: Connection = connections[left_connection]

        right_connections: list[int] = [int(x) for x in right_connections_str.split(',')]

        for right_connection in right_connections:
            if right_connection not in connections:
                connections[right_connection] = Connection(right_connection)

            right_connection_ref: Connection = connections[right_connection]

            left_connection_ref.connections.add(right_connection)
            right_connection_ref.connections.add(left_connection)

    return { "connections": connections }


def part1(processed_input: dict) -> any:
    connections: dict[int, Connection] = processed_input["connections"]

    corners: list[int] = [connection.id for connection in connections.values() if len(connection.connections) == 2]

    queue: Queue[Connection] = Queue()

    for corner in corners:
        queue.put(corner)

    seen_nodes: Set[int] = set()

    current_node: int | None
    while queue.qsize() > 0:
        next_node: int = queue.get()
        if next_node not in seen_nodes:
            current_node = next_node
            seen_nodes.add(current_node)

            for connection in connections[current_node].connections:
                queue.put(connection)
        else:
            continue
    return current_node

# Wanted to try solving it without grids which led to this monstrocity.
# Determine the distance to the target node from each of the anchor point 1, 2 and 3
# Start from the closest one and propagate coordinates outward from there
# Determine coordinates by simply checking every possible coordinate within x1-distance->x1+distance, y1-distance->y1+distance
# Until we find one that matches the distance from all anchor points
# When picking a point right next to an anchor point, this usually results in only one match, but sometimes it results in more
# To combat this, add resolved coordinates to the anchor points as well
# Run until we reach the target node
def part2(processed_input: dict) -> any:
    connections: dict[int, Connection] = processed_input["connections"]
    target: int = 2026

    distance_1: int = find_distance(connections, 1, target)
    distance_2: int = find_distance(connections, 2, target)
    distance_3: int = find_distance(connections, 3, target)

    min_distance = min(distance_1, distance_2, distance_3)

    queue: Queue[tuple[Connection, int]] = Queue()        
    seen_nodes: Set[int] = set()

    if distance_1 == min_distance:
        queue.put((1,47,30))
        constant_anchors: list[tuple] = [(2, 29,59), (3, 56,35)]
    elif distance_2 == min_distance:
        queue.put(2,29,59)
        constant_anchors: list[tuple] = [(1,47,30), (3, 56,35)]
    else:
        queue.put(3,56,35)
        constant_anchors: list[tuple] = [(1,47,30), (2, 29,59)]


    current_node: int | None = None
    while current_node != target and queue.qsize() > 0:
        a = queue.get()
        [next_node, x, y] = a
        if next_node not in seen_nodes:
            current_node = next_node
            seen_nodes.add(current_node)

            for connection in connections[current_node].connections:
                result: list[tuple[int]] = find_coordinate(processed_input, connection, constant_anchors + [(next_node, x, y)])
                if len(result) > 1:
                    continue
                if connection not in seen_nodes:
                    constant_anchors.append((connection, *result[0]))
                queue.put((connection, *result[0]))
        else:
            continue

    return current_node, x, y


def find_coordinate(processed_input: dict, target: int, anchors: list[tuple[int]]) -> list[tuple[int]]:
    connections: dict[int, Connection] = processed_input["connections"]

    distances: list = [find_distance(connections, anchors[i][0], target) for i in range(3)]

    matches = []

    for i in range(anchors[0][1] - distances[0], anchors[0][1] + distances[0] + 1):
        for j in range(anchors[0][2] - distances[0], anchors[0][2] + distances[0] + 1):
            match_all: bool = True
            for [coordinate, distance] in zip(anchors, distances):
                if abs(i - coordinate[1]) + abs(j - coordinate[2]) != distance:
                    match_all = False
                    break
            if match_all:
                matches.append((i, j))

    # Small efficiency improvement: Only actually use the amount of anchor points needed to remove ambiguity
    index = 3
    while len(matches) > 1 and index < len(anchors):
        new_distance: int = find_distance(connections, anchors[index][0], target)
        matches = [match for match in matches if abs(match[0] - anchors[index][1]) + abs(match[1] - anchors[index][2]) == new_distance]
        index += 1

    return matches


def find_distance(nodes: list[Connection], start: int, end: int) -> int:
    if start == end:
        return 0

    if end in nodes[start].connections:
        return 1

    queue: Queue[tuple[Connection, int]] = Queue()        
    seen_nodes: Set[int] = set()
    hops: int = 0

    queue.put((start, 0))


    current_node: int | None = None
    while current_node != end:
        [next_node, hops] = queue.get()
        if next_node not in seen_nodes:
            current_node = next_node
            seen_nodes.add(current_node)

            for connection in nodes[current_node].connections:
                queue.put((connection, hops+1))
        else:
            continue
    return hops



if __name__ == '__main__':
    main()
