import fileinput, itertools, functools, time


def read_input():
    records = []
    groups = []
    for line in fileinput.input():
        records.append(line.split()[0])
        groups.append([int(group) for group in line.split()[1].split(",")])
    return records, groups


# Custom Decorator function
def listToTuple(function):
    def wrapper(*args):
        args = [tuple(x) if type(x) == list else x for x in args]
        result = function(*args)
        result = tuple(result) if type(result) == list else result
        return result

    return wrapper


def possible_to_place_group(record, position, group_size):
    if record[position] not in ["?", "#"]:
        return False
    for i in range(position + 1, position + group_size):
        if record[i] not in ["?", "#"]:
            return False
    if position + group_size < len(record) and record[position + group_size] == "#":
        return False

    return True


@listToTuple
@functools.cache
def rec(record, groups, position, groups_covered):
    if groups_covered == len(groups):
        if record[position:].find("#") != -1:
            return 0
        else:
            return 1
    if position == len(record):
        return 0

    current_group_size = groups[groups_covered]
    if current_group_size > len(record) - position:
        return 0
    sum = 0
    if record[position] in ".?":
        sum += rec(record, groups, position + 1, groups_covered)
    if record[position] in "?#":
        if possible_to_place_group(record, position, current_group_size):
            sum += rec(
                record, groups, position + current_group_size + 1, groups_covered + 1
            )

    return sum


def part_one(records, groups):
    sum = 0
    for i in range(len(records)):
        sum += rec(records[i], groups[i], 0, 0)
    print(sum)


def part_two(records, groups):
    sum = 0
    for i in range(len(records)):
        sum += rec("?".join([records[i]] * 5), groups[i] * 5, 0, 0)
    print(sum)


records, groups = read_input()
start_time = time.time()
part_one(records, groups)
print(f"--- {(time.time() - start_time)} seconds ---")
start_time = time.time()
part_two(records, groups)
print(f"--- {(time.time() - start_time)} seconds ---")
