
"""
Name:                   UWE ID: 
Ahmed Zaus Zahid        25034502

VC Student ID:
S2500374
"""

import math
import re
from concurrent.futures import ProcessPoolExecutor, as_completed
import os

PATH_TO_TEXT = "task1_3_text.txt"
PATH_TO_NAMES = "task1_3_names.txt"
# estimates physical cpu count. (//2 because 2 logical cores 
# per physical core on standard hyperthreaded intel or AMD cpus
# defaults to 10 if cpu_count returns none.
# This is only an approximation of true physical core count.
# psutil would have been a better option however, I wanted to stray
# away from third-party libraries
cpu_count = max(1, (os.cpu_count() or 10) // 2) 
# ______________________________________________________________________________________________________
# --- function to split names in to groups of chunk_count:int ---
def split_to_chunks(text:str, chunk_count):
    k ,  r = divmod(len(text), chunk_count)
    chunks = []
    start = 0
    for i in range(chunk_count):
        size = k + (1 if i < r else 0)
        chunks.append(text[start:start + size])
        start += size
    return chunks


def count_names(name_chunk, text):
    counts = {}
    for name in name_chunk:
        pattern = r'\b' + re.escape(name).replace(r'\ ', r'\s+') + r'\b'
        counts[name] = len(re.findall(pattern, text, re.IGNORECASE)) 
    return counts
    
# --- helper funciton to merge final dict into one ---
def merge(partial_dicts):
    result = {}
    for d in partial_dicts:
        result.update(d)
    return result

# --- helper function to keep process count dynamic ---
def process_count(names, max_procs=cpu_count, override_cpu_count = False):
    if override_cpu_count:
        print("CPU count overridden. Running with 5 workers..")
        return 5
    n = math.ceil(math.sqrt(len(names)))
    return max(1, min(n, max_procs))

# ______________________________________________________________________________________________________

def main():
    final_count = []
    # --- load text ---
    with open(PATH_TO_TEXT) as file:
        content = file.read()
    # --- load names ---
    with open(PATH_TO_NAMES) as file:
        names = file.read()
    

    names = [n.strip() for n in names.splitlines() if n.strip()]

    # if there are issues, set override to true to use a default value of 5 for n_workers
    n_workers:int = process_count(names, override_cpu_count = False) # setting number of workers dynamically 

    # --- split list of names into chunks of n_workers -- each chunk given to one worker ---
    chunks = split_to_chunks(names ,  n_workers)

    # --- using ProcessPoolExecutor to creeate workers and submit a chunk for each worker to work on ---
    with ProcessPoolExecutor(max_workers=n_workers) as executor:
        futures = [executor.submit(count_names, chunk, content) for chunk in chunks]

        final_count = []
        for future in as_completed(futures):
            final_count.append(future.result())

    final_count = merge(final_count)

    print("\n\nName | Count\n")
    with open("task_1_3_output.txt", "w") as file:
        for name, count in final_count.items():
            file.writelines(f"{name}:{count}\n")
            print(f"{name}: {count}")
    print("\nResults saved to local file.")

if __name__ == "__main__":
    main()