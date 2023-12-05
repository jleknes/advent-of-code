import fileinput

def read_input():
    data = open(0, 'r').read().split('\n')
    seeds = data[0].split(":")[1].strip().split()
    
    #start å lese på linje 2.
    # hent linjene til neste 

    print(seeds)



read_input()