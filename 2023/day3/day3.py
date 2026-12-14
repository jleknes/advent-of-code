import fileinput, re

# sjekk


def part_two():
    sum = 0
    lines = []
    for line in fileinput.input():
        lines.append("." + line.strip() + ".")
    empty_line = "." * len(lines[0])
    lines.insert(0, empty_line)
    lines.append(empty_line)
    numbers_adj_to_star = {}
    for line_number, line in enumerate(lines):
        # Regular expression to find numbers from 1 to 3 digits
        pattern = r"\b\d{1,3}\b"

        # Find all matches along with their positions
        matches = [
            (match.group(), match.start()) for match in re.finditer(pattern, line)
        ]
        for match in matches:
            number, position = match
            print(number, position)
            star_positions = []
            for y in range(line_number - 1, line_number + 2):
                for x in range(position - 1, position + len(number) + 1):
                    # print(x,y)
                    if lines[y][x] == "*":
                        star_positions.append(f"{y}:{x}")
            print(star_positions)
            for star_position in star_positions:
                if star_position in numbers_adj_to_star:
                    numbers_adj_to_star[star_position].append(number)
                else:
                    numbers_adj_to_star[star_position] = [number]

    for key in numbers_adj_to_star:
        gear_numbers = numbers_adj_to_star[key]
        if len(gear_numbers) == 2:
            sum += int(gear_numbers[0]) * int(gear_numbers[1])
    print(numbers_adj_to_star)
    print(sum)


def part_one():
    sum = 0
    lines = []
    for line in fileinput.input():
        lines.append("." + line.strip() + ".")
    empty_line = "." * len(lines[0])
    lines.insert(0, empty_line)
    lines.append(empty_line)
    for line_number, line in enumerate(lines):
        # Regular expression to find numbers from 1 to 3 digits
        pattern = r"\b\d{1,3}\b"

        # Find all matches along with their positions
        matches = [
            (match.group(), match.start()) for match in re.finditer(pattern, line)
        ]
        for match in matches:
            number, position = match
            upper = (
                lines[line_number - 1][position - 1 : position + len(number) + 1].count(
                    "."
                )
                == len(number) + 2
            )
            sides = (
                lines[line_number][position - 1] == "."
                and lines[line_number][position + len(number)] == "."
            )
            lower = (
                lines[line_number + 1][position - 1 : position + len(number) + 1].count(
                    "."
                )
                == len(number) + 2
            )
            if not (upper and sides and lower):
                sum += int(number)

    print(sum)


part_two()
