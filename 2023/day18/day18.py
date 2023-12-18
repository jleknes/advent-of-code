import fileinput, time

from shapely.geometry import Point
from shapely.geometry.polygon import Polygon


def read_input():
    dig_plan = []
    for line in fileinput.input():
        dig_plan.append(
            (
                line.split()[0],
                int(line.split()[1]),
                line.split()[2].replace("(#", "").replace(")", ""),
            )
        )
    return dig_plan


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


def part_one(dig_plan):
    x, y = 0, 0
    points = [(x, y)]
    outer_size = 0
    for instruction in dig_plan:
        outer_size += instruction[1]
        dx, dy = directions[instruction[0]]
        x, y = x + dx * instruction[1], y + dy * instruction[1]
        points.append((x, y))
    print("outer size:", outer_size)
    print(points)
    min_x = min(point[0] for point in points)
    max_x = max(point[0] for point in points)
    min_y = min(point[1] for point in points)
    max_y = max(point[1] for point in points)
    sum = 0
    # for y in range(min_y, max_y + 1):
    #    for x in range(min_x, max_x + 1):
    #        print(x, y)

    # point = Point(x, y)
    # print(polygon.contains(point))
    # if polygon.contains(point):
    #    sum += 1
    # if is_point_inside_polygon((x, y), points):
    #    print("inside")
    #    sum += 1
    print(sum + outer_size)
    polygon = Polygon(points)
    print(polygon.area + outer_size / 2)
    print(polygon.area)


def part_two(dig_plan):
    x, y = 0, 0
    points = [(x, y)]
    outer_size = 0
    for instruction in dig_plan:
        distance = int(instruction[2][0:-1], 16)
        outer_size += distance
        dx, dy = directions[instruction[2][-1]]
        x, y = x + dx * distance, y + dy * distance
        points.append((x, y))
    polygon = Polygon(points)
    print(polygon.area + outer_size / 2 + 1)


dig_plan = read_input()
start_time = time.time()
part_one(dig_plan)
print(f"--- {(time.time() - start_time)} seconds ---")
start_time = time.time()
part_two(dig_plan)
print(f"--- {(time.time() - start_time)} seconds ---")
