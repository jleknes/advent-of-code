import fileinput, itertools, functools, time


def read_input() -> ([str], [[int]]):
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


def possible_to_place_group(record: str, group_size: int) -> bool:
    for i in range(group_size):
        if record[i] not in ["?", "#"]:
            return False
    if group_size < len(record) and record[group_size] == "#":
        return False
    return True


@listToTuple
@functools.cache
def rec(record: str, groups: [int]):
    if len(groups) == 0:
        if record.find("#") != -1:
            return 0
        else:
            return 1
    if len(record) == 0:
        return 0
    if groups[0] > len(record):
        return 0
    sum = 0
    if record[0] in ".?":
        sum += rec(record[1:], groups)
    if record[0] in "?#":
        if possible_to_place_group(record, groups[0]):
            sum += rec(record[groups[0] + 1 :], groups[1:])
    return sum


def part_one(records, groups):
    sum = 0
    for i in range(len(records)):
        sum += rec(records[i], groups[i])
    print(sum)


def part_two(records, groups):
    sum = 0
    for i in range(len(records)):
        sum += rec("?".join([records[i]] * 5), groups[i] * 5)
    print(sum)


records, groups = read_input()
start_time = time.time()
part_one(records, groups)
print(f"--- {(time.time() - start_time)} seconds ---")
start_time = time.time()
part_two(records, groups)
print(f"--- {(time.time() - start_time)} seconds ---")
