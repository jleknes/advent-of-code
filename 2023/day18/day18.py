import fileinput, time

from shapely.geometry.polygon import Polygon


def read_input():
    return [
        (direction, int(steps), point.replace("(#", "").replace(")", ""))
        for line in fileinput.input()
        for direction, steps, point in [line.split()]
    ]


directions = {
    "U": (0, -1),
    "L": (-1, 0),
    "D": (0, 1),
    "R": (1, 0),
    "3": (0, -1),
    "2": (-1, 0),
    "1": (0, 1),
    "0": (1, 0),
}


def get_area(points):
    polygon = Polygon(points)
    return round(polygon.buffer(0.5, join_style="mitre").area)


def part_one(dig_plan):
    x, y = 0, 0
    points = [(x, y)]
    for instruction in dig_plan:
        dx, dy = directions[instruction[0]]
        x, y = x + dx * instruction[1], y + dy * instruction[1]
        points.append((x, y))
    print("Part one:", get_area(points))


def part_two(dig_plan):
    x, y = 0, 0
    points = [(x, y)]
    for instruction in dig_plan:
        distance = int(instruction[2][0:-1], 16)
        dx, dy = directions[instruction[2][-1]]
        x, y = x + dx * distance, y + dy * distance
        points.append((x, y))
    print("Part two:", get_area(points))


dig_plan = read_input()
start_time = time.time()
part_one(dig_plan)
print(f"--- {(time.time() - start_time)} seconds ---")
start_time = time.time()
part_two(dig_plan)
print(f"--- {(time.time() - start_time)} seconds ---")
