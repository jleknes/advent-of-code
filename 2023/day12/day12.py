import fileinput


def read_input():
    records = []
    groups = []
    for line in fileinput.input():
        records.append(line.split()[0])
        groups.append([int(group) for group in line.split()[1].split(",")])
    return records, groups

def part_one(records, groups):
    #pseudo code
    #for hver record: tell antall # og ?
    #ta så (summen av gruppene) - (summen av #)
    # dette er antallet # som skal utplasseres.
    # arrangere disse i mulige konfigurasjoner og sjekk om 
    # konfigurasjonen er gyldig

records, groups = read_input()
print(records)
print(groups)
