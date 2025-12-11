print(f"{'BFS':^50}")
print("-"*50)

def bfs(graph,start):
    queue = []
    visited = []

    queue.append(start)
    visited.append(start)

    print(f"BFS traversal (Start from {start}) : ")
    while queue:
        m = queue.pop(0)
        print(m, end = " ")
        
        for neighbor in graph[m]:
            if neighbor not in visited:
                queue.append(neighbor)

            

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

bfs(graph,'B')
