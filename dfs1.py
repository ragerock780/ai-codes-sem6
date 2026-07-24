def dfs(start, graph):
    result = []
    visited = set()
    stack = []
    stack.append(start)

    while stack:
        node = stack.pop()  # Pop from the top of the stack (LIFO)
        if node not in visited:
            visited.add(node)
            result.append(node)
            if node in graph:
                # Add neighbours to stack in reverse order so left-most neighbour is popped first
                stack.extend(reversed(graph[node]))

    return result


graph = {}
num_nodes = int(input("Enter number of nodes: "))

for i in range(num_nodes):
    node = input("Name of the node: ")
    neighbours = input(f"Enter neighbours of {node}: ").split()
    graph[node] = neighbours

start_node = input("Enter starting node: ")
print(dfs(start_node, graph))