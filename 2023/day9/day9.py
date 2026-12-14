import fileinput


def read_input():
    return [[int(x) for x in line.split()] for line in fileinput.input()]


def generate_steps(line):
    steps = [line]
    while not all(element == 0 for element in steps[-1]):
        new_line = []
        for i in range(len(steps[-1]) - 1):
            new_line.append(steps[-1][i + 1] - steps[-1][i])
        steps.append(new_line)
    return steps


def part_one(history):
    sum = 0
    for line in history:
        steps = generate_steps(line)
        history_value = 0
        for i in range(len(steps) - 1, -1, -1):
            history_value = history_value + steps[i][-1]
        sum += history_value
    print(sum)


def part_two(history):
    sum = 0
    for line in history:
        steps = generate_steps(line)
        history_value = 0
        for i in range(len(steps) - 1, -1, -1):
            history_value = steps[i][0] - history_value
        sum += history_value
    print(sum)


history = read_input()
part_one(history)
part_two(history)
