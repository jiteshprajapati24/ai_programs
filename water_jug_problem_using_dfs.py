print(f"{'Water jug problem using DFS':^50}")
print("-"*50)

jug1 = 4
jug2 = 3
goal = 2
visited = set()
def dfs(a,b,path):
    if a == goal or b == goal:
        path.append((a,b))
        print("Steps : ")
        for steps in path:
            print(steps)
        return True

    if (a,b) in visited:
        return False

    visited.add((a,b))
    path.append((a,b))

    if dfs(jug1,b,path.copy()): return True

    if dfs(a,jug2,path.copy()): return True

    if dfs(0,b,path.copy()): return True

    if dfs(a,0,path.copy()): return True

    pour = min(a,jug2-b)
    if dfs(a-pour,b+pour,path.copy()): return True

    pour = min(b,jug1-a)
    if dfs(a+pour,b-pour,path.copy()): return True

    return False

dfs(0,0,[])
