import math

def alphabeta(node,is_max,alpha,beta,tree,evals):
    if node in evals:
        return evals[node]
    
    if is_max:
        max_value=-math.inf
        for child in tree[node]:
            value=alphabeta( child, False, alpha,beta,tree, evals)
            max_value=max(max_value,value)
            alpha=max(alpha,value)
            if beta<=alpha:
                break
        return max_value

    else:
        min_value=math.inf
        for child in tree[node]:
            value=alphabeta(child, True,alpha, beta, tree, evals)
            min_value=min(min_value,value)
            beta=min(beta,value)
            if beta<=alpha:
                break
        return min_value
    
graph = {}
num_nodes = int(input("Enter number of parent nodes: "))

for i in range(num_nodes):
    name = input("Enter the name of node: ")
    neighbour = input(f"Enter neighbours of {name}: ").split()
    graph[name] = neighbour

evals = {}
num_leaves = int(input("\nEnter number of leaf nodes: "))

for i in range(num_leaves):
    leaf_name = input("Enter leaf node name: ")
    value = int(input(f"Enter evaluation value for {leaf_name}: "))
    evals[leaf_name] = value

start_node = input("\nEnter starting root node: ")

result = alphabeta(start_node, True, -math.inf, math.inf, graph, evals)

print("\n----------------------------------")
print("Optimal value found:", result)
print("----------------------------------")