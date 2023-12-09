import math, functools, time

LEFT = 0
RIGHT = 1


def read_input():
    lines = open(0, "r").read().split("\n")
    instructions = lines[0].strip()
    paths = {}
    for line in lines[2:]:
        line = "".join(char for char in line if char not in "=,()")
        paths[line.split()[0].strip()] = line.split()[1:]
    return instructions, paths


def steps(instructions, paths, start, end_function):
    position = start
    steps = 0
    while not end_function(position):
        if instructions[steps % len(instructions)] == "L":
            position = paths[position][LEFT]
        else:
            position = paths[position][RIGHT]
        steps += 1
    return steps


def end_part_one(position):
    return position == "ZZZ"


def part_one(instructions, paths):
    print("part one: ", steps(instructions, paths, "AAA", end_part_one))


def end_part_two(position):
    return position[2] == "Z"


def part_two(instructions, paths):
    positions = [pos for pos in paths.keys() if pos[2] == "A"]
    steps_for_pos = [
        (steps(instructions, paths, position, end_part_two)) for position in positions
    ]
    print("part one: ", functools.reduce(math.lcm, steps_for_pos))


instructions, paths = read_input()

start_time = time.time()
part_one(instructions, paths)
print("--- %s seconds ---" % (time.time() - start_time))
start_time = time.time()
part_two(instructions, paths)
print("--- %s seconds ---" % (time.time() - start_time))
