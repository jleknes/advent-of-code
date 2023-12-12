import fileinput, itertools, functools, time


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


def calculate_2(record, group):
    # vet at alle # må være del av en gruppe.
    # Kan vi bruke en divide and conquer tilnærming?
    # Det er en forskjell på om strengen begynner med ? eller ikke
    # Hvis den ikke begynner med ? så vil repitisjonen av gruppene være lik

    return 0


# Custom Decorator function
def listToTuple(function):
    def wrapper(*args):
        args = [tuple(x) if type(x) == list else x for x in args]
        result = function(*args)
        result = tuple(result) if type(result) == list else result
        return result

    return wrapper


# your cached function
@listToTuple
@functools.cache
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
        combinations = rec(records[i], groups[i], 0, 0)
        print(records[i], groups[i], combinations)

        sum += combinations
        # sum += calculate(records[i], groups[i])
    print(sum)


def part_two(records, groups):
    sum = 0
    for i in range(len(records)):
        recordsum = 1
        for j in range(5):
            if j == 0:
                recordsum *= calculate(records[i], groups[i])
            else:
                if records[i][-1] == "#":
                    recordsum *= calculate(records[i], groups[i])
                else:
                    recordsum *= calculate("?" + records[i], groups[i])
        sum += recordsum
        print(i, recordsum)
    print(sum)


def count_consecutive_hashes(s, start):
    return sum(1 for _ in itertools.takewhile(lambda x: x == "#", s[start:]))


def possible_to_place_group(record, group_size, position):
    print("possible?", record, group_size, position)
    next_squares = count_consecutive_hashes(record, position + 1)
    if (
        len(record) - position >= group_size
        and all(char in "#?" for char in record[position : position + group_size])
        and (
            position + group_size < len(record) - 1
            or record[position + 1 + group_size] != "#"
        )
    ):
        return True
    else:
        return False


def rec(record, groups, position, groups_covered):
    print(
        "rec",
        record,
        groups,
        position,
        groups_covered,
        "current group size:",
        groups[groups_covered],
    )
    if groups_covered == len(groups) - 1:
        # finnes det flere springs?
        if record[position:].find("#"):
            return 0
        else:
            return 1
    if position == len(record):
        return 0

    current_group_size = groups[groups_covered]
    if current_group_size > len(record) - position:
        return 0
    sum = 0
    if record[position] == ".":
        return rec(record, groups, position + 1, groups_covered)
    elif record[position] in "?#":
        if record[position] == "?":
            # la denne være .
            sum += rec(record, groups, position + 1, groups_covered)
        # la denne være #
        current_group_size = groups[groups_covered]
        # Sjekk at det er nok plass til å plassere hele gruppen
        # Sjekk også at neste char ikke er #.
        if possible_to_place_group(record, current_group_size, position):
            sum += rec(
                record, groups, position + current_group_size + 1, groups_covered + 1
            )
    return sum


# gitt en streng, en posisjon og et visst antall utplasserte #, kan vi finne
# summen gjennom backtracking?

# altså:
# vi starter forfra.
#


records, groups = read_input()
print(records)
print(groups)
start_time = time.time()
part_one(records, groups)
print(f"--- {(time.time() - start_time)} seconds ---")
start_time = time.time()
part_two(records, groups)
print(f"--- {(time.time() - start_time)} seconds ---")
