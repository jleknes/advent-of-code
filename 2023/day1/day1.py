import fileinput, re

substitutions = {"one":"1", "two":"2","three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9"}

def part_one():
    sum = 0
    for line in fileinput.input():
        numbers = re.sub(r'[^0-9]', '', line)
        number = str(numbers[0])+str(numbers[-1]) 
        sum+=int(number)
    print(sum)


part_one()