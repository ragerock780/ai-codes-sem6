from collections import heappush, heappop

def bestfs(graph, start, heuristic, goal):
    closed_list = []
    closed_set = set()
    open_list = []
    parent_map = {}

    h_start = heuristic(start, goal)
    heappush(open_list, (h_start, start))
    parent_map[start] = None

    while open_list:
        h_value, current = heappop(open_list)
        if current == goal:
            print("goal reached")
            closed_list.append((current, parent_map[current], h_value))
            return reconstruct_path(parent_map, current)

        if current in closed_set:
            print("node already evaluated")
            continue

        closed_set.add(current)
        closed_list.append((current, parent_map[current], h_value))

        for neighbour in graph.get(current, []):
            if neighbour not in closed_set:
                h_neighbour = heuristic(neighbour, goal)
                heappush(open_list, (h_neighbour, neighbour))
                if neighbour not in parent_map:
                    parent_map[neighbour] = current

    return None


def reconstruct_path(parent_map, node):
    path = []
    current = node
    while current is not None:
        path.append(current)
        current = parent_map[current]
    return path[::-1]


graph = {}
num_nodes = int(input("Enter the number of nodes: "))
for i in range(num_nodes):
        node = input("Enter node name: ")
        neighbors = input(f"Enter neighbors of {node}: ").split()
        graph[node] = neighbors

heuristic_values = {}
for node in graph:
        h_value = int(input(f"Enter heuristic value for {node}: "))
        heuristic_values[node] = h_value
    
def heuristic(node, goal):
        return heuristic_values.get(node, float('inf'))
    
start_node = input("Enter the starting node: ")
goal_node = input("Enter the goal node: ")
    
path = bestfs(graph, start_node, goal_node, heuristic)
    
if path:
        print("\nFinal Path found:", " -> ".join(path))
else:
        print("\nNo path found.")


                     


