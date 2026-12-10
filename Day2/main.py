
import sys


'''
Note
    - Create lookup matrix for ROYGBV and the distance between each of the values 
    - Row = first value 
    - Column = next value 
    - Value at [row][col] = distance between them 
    - add Value to distance 
'''


'''
Look Up Matrix 

    r   o   y   g   b   v

r   6   1   2   3   4   5

o   5   6   1   2   3   4

y   4   5   6   1   2   3

g   3   4   5   6   1   2

b   2   3   4   5   6   1

v   1   2   3   4   5   6

'''

waypoint_lookup = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

waypoint_matrix = [
    [6, 1, 2, 3, 4, 5],
    [5, 6, 1, 2, 3, 4],
    [4, 5, 6, 1, 2, 3],
    [3, 4, 5, 6, 1, 2],
    [2, 3, 4, 5, 6, 1],
    [1, 2, 3, 4, 5, 6]
]

def swap(input: list[str], i: int, j: int) -> list[str]:

    # swap input[i] with input[j]

    # return new list with swapped elements 

    pass

def sort_by_distance(input: list[str]) -> list[str]:
    # Insertion sort based on distance from current item 

    # loop over input 

        # loop over input + 1

            # search for greatest distance or distance of 6 

            # if found, swap index to greatest distance 
        
    # return sorted list 
    pass


def read_input(path: str) -> list[str]:

    input: list[str] = []

    # Read input file into array of chars
    with open(path, mode='r', encoding='utf-8') as file:
        while char := file.read(1):
            input.append(char)

    return input

def calculate_distance_traveled(input: list[str]) -> int:

    # Distance traveled 
    distance = 0
    prev_c = 'r'

    # loop over input until end 
    for c in input:
        row = waypoint_lookup[prev_c]
        col = waypoint_lookup[c]
        distance += waypoint_matrix[row][col]

        prev_c = c

    return distance


path = sys.argv[1]
input = read_input(path)

result = calculate_distance_traveled(input)
print(result)