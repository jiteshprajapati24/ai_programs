print(f"{'Water jug problem using BFS':^50}")
print("-"*50)

jug1 = 4
jug2 = 3
goal = 2

def bfs():
    visited = set()
    queue = []

    queue.append((0,0,[]))

    while queue:
        a,b,path = queue.pop(0)
        new_path = path + [(a,b)]

        if a == goal or b == goal:
            print("Steps : ")
            for steps in new_path:
                print(steps)
            return True

        if (a,b) in visited:
            continue

        visited.add((a,b))

        queue.append((jug1,b,new_path))

        queue.append((a,jug2,new_path))

        queue.append((0,b,new_path))

        queue.append((a,0,new_path))

        pour = min(a,jug2-b)
        queue.append((a-pour, b+pour, new_path))

        pour = min(b,jug1-a)
        queue.append((a+pour, b-pour, new_path))

print("Traversl :")
bfs()
