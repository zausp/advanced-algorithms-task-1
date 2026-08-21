
"""
Name:                   UWE ID: 
Ahmed Zaus Zahid        25034502

VC Student ID:
S2500374
"""

import difflib
import csv
from collections import defaultdict 
# defaultdict creates missing keys on first access using a default factory.
# This lets you use keys that don't already exist without raising KeyError.
import heapq


PATH = "task1_4_railway_network.csv"

def validate(a, graph):
    if a in graph:
        return True
    # --- im using difflib to handle typos a little better ---
    # --- suggests close matches if station name does not match ---
    elif a not in graph:
        close = difflib.get_close_matches(a, graph.keys(), n=3)
        hint = f" Did you mean: {', '.join(close)}?" if close else ""
        print(f"'{a}' not found.{hint}")
        return False



# --- retrieves data from CSV file. also adds an additional reversed entry since the provided data is one directional
# --- even though they can be traversed both ways
def load_graph(PATH):
    graph = defaultdict(list)

    with open(PATH) as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            a , b , cost = row[0] , row[1], row[2]
            c = a.lower()
            d = b.lower()
            graph[c].append((d, int(cost)))
            graph[d].append((c, int(cost)))

        return graph

# --- retrieves smallest cost path from station 1 to 2 ---
# --- using heap priority queue to maintain the smallest value at the top ---
def dijkstra(station_1, station_2, graph):
    distances = {station: float('inf') for station in graph}
    distances[station_1] = 0
    came_from = {station_1: None}
    heap = [(0, station_1)]

    while heap:
        current_cost, current = heapq.heappop(heap)
        if current_cost > distances[current]:
            continue

        if current == station_2:
            break

        for neighbour, weight in graph[current]:
            new_cost = current_cost + weight
            if new_cost < distances[neighbour]:
                distances[neighbour] = new_cost
                came_from[neighbour] = current
                heapq.heappush(heap, (new_cost, neighbour))

    if distances[station_2] == float('inf'):
        return None, []

    path = []
    node = station_2

    while node is not None:
        path.append(node)
        node = came_from.get(node)
    path.reverse()

    return distances[station_2], path

def get_station(prompt, graph):
    while True:
        name1 = input(prompt).strip()
        name = name1.lower()
        if name == "exit":
            return None
        if validate(name, graph):
            return name
        print(f"'{name1}' is not a valid station. Try again.")

def main():
    graph = load_graph(PATH)
    while True:
        print("\nType 'exit' to quit program or...")
        a = get_station("Enter the name of station 1: \n", graph)
        if a is None:
            break
        b = get_station("Enter the name of station 2: \n", graph)
        if b is None:
            break
        cost, path = dijkstra(a, b, graph)
        if cost is None:
            print("No route found between these stations.")
        else:
            print(f"Cheapest cost: {cost}")
            print("Route: " + " -> ".join(path))


if __name__ == "__main__":
    main()