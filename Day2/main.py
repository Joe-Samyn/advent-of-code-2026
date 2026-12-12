
import sys


'''
Note
    - 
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

def swap(input: list[str], i: int, j: int):
    '''Swap element at index `i` with element at index `j`'''
    temp = input[j]
    input[j] = input[i]
    input[i] = temp


def maximize_distance(input: list[str]) -> int:
    input.insert(0, 'r')

    # Insertion sort based on distance from current item 
    total_distance = 0

    # loop over input 
    for index, element in enumerate(input):

        max_dist = 0
        # loop over input + 1
        for j in range(index+1, len(input)):
            row = waypoint_lookup[element]
            column = waypoint_lookup[input[j]]
            distance = waypoint_matrix[row][column]

            # Check for new maximum distance
            if distance > max_dist:
                max_dist = distance
                swap(input, index+1, j)

        total_distance += max_dist

    return total_distance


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

# Calculate distance from original input 
result = calculate_distance_traveled(input)
print(f"Distance Traveled: {result}")

# Maximize distance 
max_result = maximize_distance(input)
print(f"Maximum Distance: {max_result}")