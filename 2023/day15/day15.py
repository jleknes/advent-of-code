def read_input():
    return open(0).readline().strip().split(",")


def hash(sentence: str) -> int:
    current_value = 0
    for element in sentence:
        current_value += ord(element)
        current_value *= 17
        current_value %= 256
    return current_value


def part_one(init):
    sum = 0
    for element in init:
        sum += hash(element)

    print(sum)


part_one("HASH")
init = read_input()
part_one(init)
