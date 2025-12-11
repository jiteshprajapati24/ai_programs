print(f"{'Tic Tac Toe':^50}")
print("-"*50)

board = [' ' for _ in range(9)]
def print_board():
    print(f"\n {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")

def check_win(player):

    wins = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]

    for a,b,c in wins:
       if board[a] == player and board[b] == player and board[c] == player:
           return True

    return False

def tic_tac_toe():

    turn = 'X'
    count = 0

    while count < 9:        
        print_board()
        print(f"player {turn}'s turn : ")

        try:
            move = int(input("Enter a position (1-9) : ")) - 1

            if move < 0 or move > 8 or board[move] != ' ':
                print("Invalid Move.")
                continue
            
            board[move] = turn
            count += 1

            if check_win(turn):
                print_board()
                print(f"Player {turn}'s is win.")
                return

            if turn == 'X':
                turn = 'O'
            else:
                turn = 'X'

        except ValueError:
            print("Move must be in digit.")

    print_board()
    print("It's Tie.")

tic_tac_toe()
