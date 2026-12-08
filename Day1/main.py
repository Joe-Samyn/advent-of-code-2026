
import sys
import math

# Read file and convert to array of integer inputs
def read_file(path: str) -> list[int]:

    input = []
    # Open file 
    with open(file=path, mode='r', encoding='utf_8') as file:
         # Read each line and convert to int 
        for line in file:
            # add line to list 
            n = int(line)
            input.append(n)


    return input


'''
Dictionaries aren't ordered though... 
'''
def process_input(input: list[int]) -> dict[int, int]:
    # iterate input and count frequency of entries 
    frequencies = {}
    for n in input:
        if n not in frequencies:
            frequencies[n] = 1
        else:
            f = frequencies[n]
            frequencies[n] = f + 1


    # sort descending by frequency count
    sorted_frequencies = dict(sorted(frequencies.items(), key=lambda item: item[1]))

    # return sorted dictionary? 
    return sorted_frequencies


def compute_product(frequencies: dict[int, int]) -> int:
    # get top three frequencies 
    top_frequencies = list(frequencies.keys())[:3]
    print(top_frequencies)

    # compute product
    result = math.prod(top_frequencies)

    # return product
    return result


file_path = sys.argv[1]

input = read_file(file_path)
frequencies = process_input(input)
result = compute_product(frequencies)

print(result)