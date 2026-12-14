import fileinput


def part_two():
    sum = 0
    winning_numbers = {}
    numbers_you_have = {}
    for line in fileinput.input():
        card_number = int(line.split(":")[0].split()[1])
        winning_numbers[card_number] = set(
            line.split(":")[1].split("|")[0].strip().split()
        )
        numbers_you_have[card_number] = line.split(":")[1].split("|")[1].strip().split()

    cards = {}
    for i in range(1, len(winning_numbers) + 1):
        cards[i] = 1

    for i in range(1, len(winning_numbers) + 1):
        matches = 0
        for number_you_have in numbers_you_have[i]:
            if number_you_have in winning_numbers[i]:
                matches += 1
        for j in range(i + 1, i + matches + 1):
            cards[j] += cards[i]
    for key in cards:
        sum += cards[key]
    print(sum)


def part_one():
    sum = 0
    for line in fileinput.input():
        game_number = int(line.split(":")[0].split()[1])
        winning_numbers = set(line.split(":")[1].split("|")[0].strip().split())
        numbers_you_have = line.split(":")[1].split("|")[1].strip().split()
        print(winning_numbers, numbers_you_have)
        matches = 0
        for number_you_have in numbers_you_have:
            if number_you_have in winning_numbers:
                matches += 1
        if matches > 0:
            points = pow(2, matches - 1)
            sum += points
    print(sum)


part_two()
