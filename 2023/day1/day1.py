import fileinput, re

substitions = {
    "1": "1",
    "2": "2",
    "3": "3",
    "4": "4",
    "5": "5",
    "6": "6",
    "7": "7",
    "8": "8",
    "9": "9",
}

substitions2 = {
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
    "1": "1",
    "2": "2",
    "3": "3",
    "4": "4",
    "5": "5",
    "6": "6",
    "7": "7",
    "8": "8",
    "9": "9",
}


def find_first(line, include_words):
    dict = substitions2 if include_words else substitions
    indexes = [line.find(word) for word in dict.keys()]
    to_substitute = list(dict)[indexes.index(min([i for i in indexes if i > -1]))]
    return dict[to_substitute]


def find_last(line, include_words):
    dict = substitions2 if include_words else substitions
    indexes = [line.rfind(word) for word in dict.keys()]
    to_substitute = list(dict)[indexes.index(max(indexes))]
    return dict[to_substitute]


def part_two():
    sum = 0
    for line in fileinput.input():
        number = int(find_first(line, True) + find_last(line, True))
        sum += number
        print(number)
    print(sum)


def part_one():
    sum = 0
    for line in fileinput.input():
        number = int(find_first(line, False) + find_last(line, False))
        sum += number
        print(number)
    print(sum)


# part_one()
part_two()
