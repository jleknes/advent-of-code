import fileinput


def read_input():
    grid = [line.strip() for line in fileinput.input()]
    galaxies = []
    for i in range(len(grid)):
        positions = [j for j in range(len(grid[i])) if grid[i].startswith("#", j)]
        for position in positions:
            galaxies.append((i, position))

    return galaxies


def find_empty_rows_and_cols(galaxies):
    rows_with_galaxies = set()
    cols_with_galaxies = set()
    for galaxy in galaxies:
        rows_with_galaxies.add(galaxy[0])
        cols_with_galaxies.add(galaxy[1])
    return rows_with_galaxies, cols_with_galaxies


def calculate_distances(galaxies, empty_size):
    rows_with_galaxies, cols_with_galaxies = find_empty_rows_and_cols(galaxies)
    sum = 0
    for i in range(len(galaxies)):
        for j in range(i + 1, len(galaxies)):
            distance = abs(galaxies[i][0] - galaxies[j][0]) + abs(
                galaxies[i][1] - galaxies[j][1]
            )
            for y in range(
                min(galaxies[i][0], galaxies[j][0]), max(galaxies[i][0], galaxies[j][0])
            ):
                if y not in rows_with_galaxies:
                    distance += empty_size - 1
            for x in range(
                min(galaxies[i][1], galaxies[j][1]), max(galaxies[i][1], galaxies[j][1])
            ):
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
