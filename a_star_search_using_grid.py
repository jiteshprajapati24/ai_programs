print(f"{'A star search using grid':^50}")
print("-"*50)

grid = [
        [0,0,1,0,1],
        [1,0,0,0,1],
        [0,1,0,1,0],
        [0,1,0,0,1],
        [1,0,0,0,0]
    ]

def get_h(node,goal):
    return abs(node[0] - goal[0])+abs(node[1] - goal[1])

def a_star_grid(start,goal):
    visited = set()
    open_list = []

    h_value = get_h(start,goal)
    open_list.append((h_value,0,start,[start]))

    while open_list:
        open_list.sort()

        f,g,node,path = open_list.pop(0)

        if node == goal:
            return path

        if node in visited:
            continue

        visited.add(node)

        moves = [
            (-1,0),(1,0),
            (0,-1),(0,1)
            ]

        for move in moves:
            new_r = node[0] + move[0]
            new_c = node[1] + move[1]
            neighbor = (new_r,new_c)

            if 0 <= new_r < len(grid) and 0 <= new_c < len(grid[0]):

                if grid[new_r][new_c] == 1:
                    continue

                if neighbor not in visited:
                    new_g = g + 1
                    new_f = new_g + get_h(neighbor,goal)
                    new_path = path + [neighbor]

                    open_list.append((new_f,new_g,neighbor,new_path))

    return "No path found."

start_pos = (0,0)
goal_pos = (4,4)

print(a_star_grid(start_pos,goal_pos))

                
