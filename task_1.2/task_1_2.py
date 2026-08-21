
"""
Name:                   UWE ID: 
Ahmed Zaus Zahid        25034502

VC Student ID:
S2500374
"""

from bisect import bisect_left, bisect_right
import time

PATH_TO_NUMBERS= "task1_2_numbers.txt"
PATH_TO_OPS= "task1_2_operations.txt"


# --- loads numbers from provided file and returns sorted list ---

def load_numbers(path:str) -> list[int]:
    with open(path) as file:
        content = file.read()
    numbers = content.split()
    final = [int(num) for num in numbers]
    final.sort()
    return final



# ___________________________________________________________________________________________________________________

# --- loads operations (1 for search, 2 for insert, 3 for delete) for every number. ---
# --- utilised tuples over dictionaries as dictionaries require more overhead than necessary for how simple the data is ---

def load_operations(path:str) -> list[tuple]:
    with open(path) as file:
        ops = []
        for line in file:
            op , number = line.split()
            ops.append((int(op), int(number)))
    # print(ops)
    return ops



# ___________________________________________________________________________________________________________________

# bisect_left() finds the left-most occurrence of an element in a list if exists and returns the index.
# bisect_right() finds the right-most occurence of an element in a list and returns the index

def search(val):
    i = bisect_left(numbers, val)
    return i < len(numbers) and numbers[i] == val
    

def insert(val):
    i = bisect_right(numbers , val)
    numbers.insert(i, val)
    return True


def delete(val):
    low = bisect_left(numbers, val)
    high = bisect_right(numbers, val)
    if low < high:
        del numbers[low:high]
        return (True, (high - low))

    
# ___________________________________________________________________________________________________________________

numbers = load_numbers(PATH_TO_NUMBERS)
operations = load_operations(PATH_TO_OPS)
# print(len(numbers))

def main():
    results = []
    t2 = time.perf_counter()
    for op, val in operations:
        if op == 1:
            results.append(f"SEARCH {val}: {'FOUND' if search(val) else 'NOT FOUND'}")
        elif op == 2:
            insert(val)
            results.append(f"INSERT {val}: SUCCESS")
        elif op == 3:
            status, count = delete(val)
            results.append(f"DELETE {val}: removed {count} occurrences")
    t3 = time.perf_counter()
    print(f"Time taken for operations: {t3 - t2:.6f} s")

    with open("operations_log.txt", "w") as f:
        f.write("\n".join(results))
    print("Saved operations log to file..")

# __________________________________________________________________________________________________________________

    # with open("output.txt", "w") as file:
    #     output = [num for num in map(str, numbers)]
    #     for num in output:
    #         file.write(f"{num} ")

if __name__ == "__main__":
    main()

