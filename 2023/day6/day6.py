def ways_to_win(time, distance_to_beat):
    # ways to win kan uttrykkes som en rekke
    # minste t som vinner = 
    # høyeste t som vinner = 
    # rekke: t-1, (t-2)*2, (t-3)*3
    # 

    ways = 0
    for t in range (1, time):
        race_dist = (time-t)*t
        print (t, race_dist)
        if race_dist>distance_to_beat:
            ways+=1
    return ways

def read_input():
    lines = open(0, 'r').read().split('\n')
    times = [int(x) for x in lines[0].split(":")[1].strip().split()]
    distances = [int(x) for x in lines[1].split(":")[1].strip().split()]
    return times, distances

def part_one(times, distances):
    product=1
    for i in range (len(times)):
        product*=ways_to_win(times[i],distances[i])

    print(product)

def part_two(times, distances):
    time = ''.join(str(e) for e in times)
    distance = ''.join(str(e) for e in distances)
    print(distances)

times, distances = read_input()
part_one(times,distances)
part_two(times,distances)
