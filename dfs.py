print(f"{'DFS':^50}")
print("-"*50)

def dfs(graph,node,visited = None):
    if visited is None:
        visited = set()

    visited.add(node)

    # PRE
    print(node, end = " ")
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph,neighbor,visited)

    # POST
##    print(node, end = " ")

graph = {
        'A' : ['B','C'],
        'B' : ['D','E'],
        'C' : ['F','G'],
        'D' : ['H'],
        'E' : [],
        'F' : [],
        'G' : [],
        'H' : []
    }

##print(f"DFS traversal with post order (start from A) : ")
print(f"DFS traversal with pre order (start from A) : ")
dfs(graph,'A')
