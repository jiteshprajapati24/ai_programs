def tower_of_hanoi(node,start,middle,end):
    if node == 1:
        print(f"Disk 1 move from {start} to {end}.")
        return

    tower_of_hanoi(node-1,start,end,middle)
    print(f"Disk {node} move from {start} to {end}.")
    tower_of_hanoi(node-1,middle,start,end)

tower_of_hanoi(3,'A','B','C')
