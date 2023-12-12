import fileinput, itertools


def read_input():
    records = []
    groups = []
    for line in fileinput.input():
        records.append(line.split()[0])
        groups.append([int(group) for group in line.split()[1].split(",")])
    return records, groups


def verify(record, group):
    groups = list(filter(None, record.split(".")))
    for i in range(len(groups)):
        if len(groups[i]) != group[i]:
            return False
    return True


def calculate(record, group):
    groupsum = sum(group)
    damaged_springs = record.count("#")
    indexes = [i for i, ch in enumerate(record) if ch == "?"]
    combinations = list(itertools.combinations(indexes, groupsum - damaged_springs))
    valid_combinations = 0
    for combination in combinations:
        if verify(
            "".join(
                "#" if i in combination or c == "#" else "."
                for i, c in enumerate(record)
            ),
            group,
        ):
            valid_combinations += 1

    print(valid_combinations)
    return valid_combinations


def part_one(records, groups):
    sum = 0
    for i in range(len(records)):
        sum += calculate(records[i], groups[i])
    print(sum)


records, groups = read_input()
print(records)
print(groups)
part_one(records, groups)
