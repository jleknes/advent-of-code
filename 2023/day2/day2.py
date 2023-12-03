import fileinput
from functools import reduce

MAX_VALUES = {
    "red": 12,
    "green": 13,
    "blue": 14
}

def possible_game(subsets):
    for subset in subsets:
        for revealed_cubes in subset.split(","):
            number_revealed, color = revealed_cubes.strip().split()
            if int(number_revealed)>MAX_VALUES[color]:
                return False
    return True
            
def part_one():
    sum = 0
    for line in fileinput.input():
        game_number = int(line.split(":")[0].split()[1])
        subsets = line.split(":")[1].split(";")
        if (possible_game(subsets)):
            sum+=game_number
    print(sum)

def part_two():
    sum = 0
    for line in fileinput.input():
        #game_number = int(line.split(":")[0].split()[1])
        cube_counts = line.split(":")[1].replace(";",",").split(",")
        max_counts = {}
        for cube_count in cube_counts:
            num_cubes = int(cube_count.split()[0].strip())
            cube_color = cube_count.split()[1].strip()
            if cube_color not in max_counts:
                max_counts[cube_color]=num_cubes
            elif (num_cubes>max_counts[cube_color]):
                max_counts[cube_color]=num_cubes
                
        power = reduce(lambda x, y: x*y, max_counts.values())
        sum+=power
    print(sum)



part_two()