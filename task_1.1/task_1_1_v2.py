
"""
Name:                   UWE ID: 
Ahmed Zaus Zahid        25034502

VC Student ID:
S2500374
"""

from collections import Counter

# -- path to numbers ---
PATH = "task1_1_numbers.txt" 


def load_array(devmode=False) -> list[int]:
    if devmode: # used this to feed custom lists for use during testing
        return [1, 2, 3, 3, 2, 1]
    else:
        with open(PATH) as file:
            content = file.read()
        str_numbers = content.split()
        int_numbers = [int(num) for num in str_numbers]
        return int_numbers


def keep():
    numbers = load_array()
    counter = Counter(numbers)
    target = {num:c // 2 for num, c in counter.items()}
    seen = {}
    final = []

    for num in numbers:
        k = seen.get(num, 0)
        if k == target[num]:
            final.append(num)
        seen[num] = k + 1
    return final



def main():
    final = keep()
    with open("task_1_1_output.txt", "w") as file:
        for item in final:
            file.write(f"{item} ")
    print(final[0:50])
if __name__ == "__main__":
    main()