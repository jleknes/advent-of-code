import re
from collections import deque


def read_input():
    return open(0).readline().strip().split(",")


def hash(sentence: str) -> int:
    current_value = 0
    for element in sentence:
        current_value += ord(element)
        current_value *= 17
        current_value %= 256
    return current_value


def part_one(init_sequence):
    sum = 0
    for element in init_sequence:
        sum += hash(element)
    print("part one:", sum)


def part_two(init_sequence):
    boxes = [{} for _ in range(256)]
    for element in init_sequence:
        label = re.split("=|-", element)[0]
        operation, focal_length = (
            ("=", int(element[-1])) if "=" in element else ("-", 0)
        )
        box_number = hash(label)

        if operation == "=":
            if label in boxes[box_number]:
                boxes[box_number][label] = focal_length
            else:
                boxes[box_number][label] = focal_length

        if operation == "-":
            if label in boxes[box_number]:
                del boxes[box_number][label]

    sum = 0
    for box_number, box in enumerate(boxes):
        for position, (label, focal_length) in enumerate(box.items()):
            focusing_power = (box_number + 1) * (position + 1) * focal_length
            sum += focusing_power
    print("part two:", sum)


init_sequence = read_input()
part_one(init_sequence)
part_two(init_sequence)
