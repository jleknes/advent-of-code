
import fileinput
from collections import Counter
from functools import cmp_to_key 
from dataclasses import dataclass
from itertools import combinations

FIVE_OF_A_KIND=7
FOUR_OF_A_KIND=6
FULL_HOUSE=5
THREE_OF_A_KIND=4
TWO_PAIR=3
ONE_PAIR=2
HIGH_CARD=1

@dataclass
class Hand:
    cards: str
    bid: int

def get_type(hand: Hand):
    counter = Counter(hand.cards)
    if 5 in counter.values():
        return FIVE_OF_A_KIND
    elif 4 in counter.values():
        return FOUR_OF_A_KIND
    elif 3 in counter.values() and 2 in counter.values():
        return FULL_HOUSE
    elif 3 in counter.values():
        return THREE_OF_A_KIND
    elif Counter(counter.values())[2]==2:
        return TWO_PAIR
    elif 2 in counter.values():
        return ONE_PAIR
    else:
        return HIGH_CARD

def generate_permutations(s, wildcard='J', replacements='23456789AQKT'):
    """
    Generate all permutations of a string where the wildcard character can be replaced
    with any character from the replacements string.
    """
    if wildcard not in s:
        # Base case: no wildcard, return the string as is
        return [s]
    else:
        permutations = []
        wildcard_index = s.index(wildcard)  # Find the position of the wildcard
        # Recursively generate permutations for each replacement character
        for char in replacements:
            # Replace the wildcard with the current character and recurse
            new_s = s[:wildcard_index] + char + s[wildcard_index + 1:]
            permutations.extend(generate_permutations(new_s, wildcard, replacements))
        return permutations
        
def get_type_joker(hand: Hand):
    if 'J' in hand.cards:
        replacements="".join(set(hand.cards.replace('J','')))
        if len(replacements)==0:
            print(hand.cards)
            replacements='23456789AQKT'
        permutations = generate_permutations(hand.cards, replacements=replacements)
        highest_type = 0
        for permutation in permutations:
            type = get_type(Hand(permutation,hand.bid))
            if type>highest_type:
                highest_type=type
        return highest_type
    else: return get_type(hand)

def read_input():
    hands = []
    for line in fileinput.input():
        hands.append(Hand(line.split()[0], int(line.split()[1])))
    return hands

def compareHands(hand1: Hand, hand2: Hand):
    substitution = {'A':14, 'K':13, 'Q':12, 'J':11, 'T':10}
    if get_type(hand1)==get_type(hand2):        
        for i in range(len(hand1.cards)):
            card1 = hand1.cards[i]
            card2 = hand2.cards[i]            
            if card1 in substitution:
                card1 = substitution[card1]
            else:
                card1 = int(card1)
            if card2 in substitution:
                card2 = substitution[card2]
            else:
                card2 = int(card2)
            if card1!=card2:
                if card1<card2:
                    return -1
                else:
                    return 1
    else:
        if get_type(hand1)<get_type(hand2):
            return -1
        else:
            return 1

def compareHands_2(hand1: Hand, hand2: Hand):
    substitution = {'A':14, 'K':13, 'Q':12, 'J':1, 'T':10}
    if get_type_joker(hand1)==get_type_joker(hand2):        
        for i in range(len(hand1.cards)):
            card1 = hand1.cards[i]
            card2 = hand2.cards[i]            
            if card1 in substitution:
                card1 = substitution[card1]
            else:
                card1 = int(card1)
            if card2 in substitution:
                card2 = substitution[card2]
            else:
                card2 = int(card2)
            print(hand1.cards, card1, hand2.cards, card2)
            if card1!=card2:
                if card1<card2:
                    return -1
                else:
                    return 1
    else:
        if get_type_joker(hand1)<get_type_joker(hand2):
            return -1
        else:
            return 1


def part_one(hands):    
    sorted_hands = sorted(hands, key=cmp_to_key(compareHands))
    total_winnings = 0
    print(sorted_hands)
    for i in range(len(sorted_hands)):
        total_winnings+=(i+1)*int(sorted_hands[i].bid)
    print(total_winnings)

def part_two(hands):
    sorted_hands = sorted(hands, key=cmp_to_key(compareHands_2))
    total_winnings = 0
    
    print(sorted_hands)
    for i in range(len(sorted_hands)):
        print(hands[i], get_type_joker(hands[i]))
        total_winnings+=(i+1)*int(sorted_hands[i].bid)
    print(total_winnings)


hands = read_input()
part_one(hands)
part_two(hands)