def hill_climbing(start, graph, h):
    path = [start]
    current = start

    while True:
        neighbours = graph.get(current, [])
        next_node = None
        best_h = h[current]

        for neighbour in neighbours:
            if h[neighbour] < best_h:
                if next_node is None or h[neighbour]<h[next_node]:
                    best_h = h[neighbour]
                    next_node = neighbour
            
        if next_node is None:
            break

        current = next_node
        path.append(current)

    return path

graph = {}
num_nodes = int(input("Enter number of nodes: "))

for i in range(num_nodes):
    name = input("Enter char for each graph: ")
    neighbour = input(f"Enter neighbours of {name}: ").split()
    graph[name] = neighbour

heuristic = {}
for node in graph:
    h_value = float(input(f"Enter heuristic value for {node}: "))
    heuristic[node] = h_value

start = input("Enter starting node: ")
result = hill_climbing(start, graph, heuristic)
print("Hill climbing path:", result)
