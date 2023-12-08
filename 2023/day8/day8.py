import time

LEFT = 0
RIGHT = 1


def read_input():
    lines = open(0, 'r').read().split('\n')
    instructions = lines[0].strip()
    paths = {}
    for line in lines[2:]:
        current_node = line.split("=")[0].strip()
        left, right = line.split("=")[1].strip().replace("(","").replace(")","").split(",")
        paths[current_node]=[left.strip(), right.strip()]
    return instructions, paths

def end(positions):
    z_nodes = 0
    for position in positions:
        if position[2]=="Z":
            z_nodes+=1
    if z_nodes==len(positions):
        return True
    else:
        return False

def part_two(instructions, paths):
    print(paths.keys())
    positions = [pos for pos in paths.keys() if pos[2]=="A"]
    print(positions)
    time.sleep(1)
    #position="AAA"
    steps=0
    while not end(positions):
        if instructions[steps%len(instructions)]=="L":
            for i in range(len(positions)):
                positions[i]=paths[positions[i]][LEFT]
        else:
            for i in range(len(positions)):
                positions[i]=paths[positions[i]][LEFT]
        steps+=1
        print(steps, positions)
        #time.sleep(1)
    print(steps)


def part_one(instructions, paths):
    position="AAA"
    steps=0
    while position!="ZZZ":        
        if instructions[steps%len(instructions)]=="L":
            position=paths[position][LEFT]
        else:
            position=paths[position][RIGHT]
        steps+=1
        print(steps, position)
    print(steps)



instructions, paths = read_input()
print(instructions)
print(paths)
#part_one(instructions, paths)
part_two(instructions, paths)
