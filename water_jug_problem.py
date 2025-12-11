print(f"{'Water jug problem':^50}")
print("-"*50)

jug1 = 4
jug2 = 3
goal = 2
def main_menu():
    a = 0
    b = 0
    path = []
    path.append((0,0))

    while True:
        if a == goal or b == goal:
            print("Congratulation you achive the goal.")
            break

        print("1. Fill jug1.")
        print("2. Fill jug2.")
        print("3. Empty jug1.")
        print("4. Empty jug2.")
        print("5. Pour water from jug1 to jug2.")
        print("6. Pour water from jug2 to jug1.")
        print("0. Exit")

        try:
            ch = int(input("Enter your choice : "))
        except ValueError:
            print("Choice must be number.")
            continue

        if ch == 1:
            a = jug1

        elif ch == 2:
            b = jug2

        elif ch == 3:
            if a == 0:
                print("Jug1 is already Empty.")
                continue
            else:
                a = 0

        elif ch == 4:
            if b == 0:
                print("Jug2 is already Empty.")
                continue
            else:
                b = 0

        elif ch == 5:
            if a == 0:
                print("Cannot pouring the water from jug1 to jug2 because jug1 is empty.")
                continue
            else:
                pour = min(a,jug2-b)
                a -= pour
                b += pour

        elif ch == 6:
            if b == 0:
                print("Cannot pouring the water from jug2 to jug1 because jug2 is empty.")
                continue
            else:
                pour = min(b,jug1-a)
                a += pour
                b -= pour

        elif ch == 0:
            print("Thank You.")
            break

        else:
            print("Invalid choice. Try again.....")


        path.append((a,b))

        print(path)

main_menu()
