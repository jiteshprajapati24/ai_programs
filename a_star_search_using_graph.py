print(f"{'A star problem using graph':^50}")
print("-"*50)


def a_star(start,goal):
    visited = set()
    open_list = []

    initial_h = heuristic[start]
    # g=path_value, f=g+h, node, path   
    open_list.append((initial_h,0,start,[start]))

    while open_list:
        open_list.sort()

        f,g,node,path = open_list.pop(0)

        if node == goal:
            return path, f

        if node in visited:
            continue

        visited.add(node)

        for neighbor,distance in graph[node].items():
            if neighbor not in visited:
                new_g = g + distance
                new_f = new_g + heuristic[neighbor]
                new_path = path + [neighbor]

                open_list.append((new_f,new_g,neighbor,new_path))

    return None,0
                


graph = {
        'A' : {'B':3, 'C':5},
        'B' : {'D':7, 'E':2},
        'C' : {'F':1, 'G':4},
        'D' : {'H':6, 'I':8},
        'E' : {'J':9},
        'F' : {},
        'G' : {},
        'H' : {},
        'I' : {},
        'J' : {}
    }

heuristic = {
        'A' : 4,
        'B' : 3,
        'C' : 2,
        'D' : 8,
        'E' : 7,
        'F' : 5,
        'G' : 2,
        'H' : 4,
        'I' : 6,
        'J' : 0
    }

path, cost = a_star('A','J')
print(f"Path : {path}")
print(f"Cost : {cost}")
