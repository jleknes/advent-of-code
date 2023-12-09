import re, time
from dataclasses import dataclass, field


@dataclass(order=True)
class Conversion:
    sort_index: int = field(init=False, repr=False)
    destination: int
    source: int
    range_length: int

    def __post_init__(self):
        self.sort_index = self.source

    def convert(self, number) -> int:
        if number >= self.source and number - self.source < self.range_length:
            return self.destination + (number - self.source)
        else:
            return number

    def source_overlap(self, start, end) -> bool:
        if end >= self.source and start <= self.source + self.range_length:
            return True
        else:
            return False

    def destination_range(self, start, end) -> (int, int):
        source_end = self.source + self.range_length
        delta = self.destination - self.source
        return (max(self.source, start) + delta, min(source_end, end) + delta)


def contains_exactly_three_numbers(line):
    # Find all numbers in the line
    numbers = re.findall(r"\b\d+\b", line)
    # Check if there are exactly three numbers
    return len(numbers) == 3


def read_input():
    lines = open(0, "r").read().split("\n")
    seeds = [int(x) for x in lines[0].split(":")[1].strip().split()]

    conversions = []
    i = -1
    for line in lines[2:]:
        if line.find(":") > 0:
            i += 1
            conversions.append([])
        if contains_exactly_three_numbers(line):
            destination, source, range_length = [int(x) for x in line.split()]
            conversion = Conversion(destination, source, range_length)
            conversions[i].append(conversion)
    for conversion in conversions:
        conversion.sort()

    return seeds, conversions


def part_one(seeds, conversions):
    min_location = 2**63 - 1
    for seed in seeds:
        number = seed
        for conversion in conversions:
            for conv in conversion:
                if conv.convert(number) != number:
                    number = conv.convert(number)
                    break
        if number < min_location:
            min_location = number

    print(min_location)


def lowest(start, end, step, conversions):
    if step == len(conversions):
        return start
    low_val = 2**63 - 1
    prev_end = start
    for conversion in conversions[step]:
        if conversion.source_overlap(start, end):
            if prev_end < conversion.source:
                lowest_from_this_interval = lowest(
                    prev_end, conversion.source - 1, step + 1, conversions
                )
                if lowest_from_this_interval < low_val:
                    low_val = lowest_from_this_interval
            dest_start, dest_end = conversion.destination_range(start, end)
            assert dest_start <= dest_end
            if conversion.source < prev_end:
                prev_end = prev_end + dest_end - dest_start + 1
            else:
                prev_end = conversion.source + (dest_end - dest_start) + 1
            lowest_from_this_interval = lowest(
                dest_start, dest_end, step + 1, conversions
            )
            if lowest_from_this_interval < low_val:
                low_val = lowest_from_this_interval
    if prev_end <= end:
        assert end - prev_end <= end - start
        lowest_from_this_interval = lowest(prev_end, end, step + 1, conversions)
        if lowest_from_this_interval < low_val:
            low_val = lowest_from_this_interval
    return low_val


def part_two(seeds, conversions):
    min_val = 2**63 - 1
    for i in range(0, len(seeds), 2):
        # inclusive interval
        interval = (seeds[i], seeds[i] + seeds[i + 1] - 1)
        low = lowest(interval[0], interval[1], 0, conversions)
        if low < min_val:
            min_val = low
    print(min_val)


def solve():
    seeds, conversions = read_input()
    start_time = time.time()
    part_one(seeds, conversions)
    print("--- %s seconds ---" % (time.time() - start_time))
    start_time = time.time()
    part_two(seeds, conversions)
    print("--- %s seconds ---" % (time.time() - start_time))


solve()
