import fileinput, itertools

from dataclasses import dataclass


@dataclass
class Galaxy:
    x: int
    y: int


def read_input():
    grid = [line.strip() for line in fileinput.input()]
    galaxies = []
    for i in range(len(grid)):
        positions = [j for j in range(len(grid[i])) if grid[i].startswith("#", j)]
        for position in positions:
            galaxies.append(Galaxy(i, position))

    return galaxies


def find_empty_rows_and_cols(galaxies: [Galaxy]):
    rows_with_galaxies = set()
    cols_with_galaxies = set()
    for galaxy in galaxies:
        rows_with_galaxies.add(galaxy.y)
        cols_with_galaxies.add(galaxy.x)
    return rows_with_galaxies, cols_with_galaxies


def calculate_distances(galaxies, empty_size):
    rows_with_galaxies, cols_with_galaxies = find_empty_rows_and_cols(galaxies)
    sum = 0
    for galaxy1, galaxy2 in itertools.combinations(galaxies, 2):
        distance = abs(galaxy1.y - galaxy2.y) + abs(galaxy1.x - galaxy2.x)
        for y in range(min(galaxy1.y, galaxy2.y), max(galaxy1.y, galaxy2.y)):
            if y not in rows_with_galaxies:
                distance += empty_size - 1
        for x in range(min(galaxy1.x, galaxy2.x), max(galaxy1.x, galaxy2.x)):
            if x not in cols_with_galaxies:
                distance += empty_size - 1
        sum += distance
    return sum


def part_one(galaxies):
    print(calculate_distances(galaxies, 2))


def part_two(galaxies):
    print(calculate_distances(galaxies, 1000000))


galaxies = read_input()
part_one(galaxies)
part_two(galaxies)
