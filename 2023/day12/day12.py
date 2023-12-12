import fileinput


def read_input():
    records = []
    groups = []
    for line in fileinput.input():
        records.append(line.split()[0])
        groups.append([int(group) for group in line.split()[1].split(",")])
    return records, groups


records, groups = read_input()
print(records)
print(groups)
