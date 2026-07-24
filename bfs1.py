from collections import deque

def bfs(start,graph):
    result=[]
    visited=set()
    queue=deque()
    queue.append(start)

    while queue:
       node=queue.popleft()
       if node not in visited:
         visited.add(node)
         result.append(node)
         if node in graph:
           queue.extend(graph[node])
    
    return result


graph={}
num_nodes=int(input("Enter number of nodes"))

for i in range (num_nodes):
  node=input("Name of the node: ")
  neighbours=input("Enter neighbours of {node} ").split()
  graph[node]=neighbours

start_node=input("Enter starting node ")
print(bfs(start_node,graph))