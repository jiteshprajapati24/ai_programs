print(f"{'Tic Tac Toe using min max algorithm':^50}")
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

def minimax(board,is_ai_turn):

    if check_win('X'): return -1
    if check_win('O'): return 1
    if ' ' not in board: return 0

    if is_ai_turn:
        best_score = -100
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(board,False)
                board[i] = ' '
                best_score = max(score,best_score)

        return best_score

    else:
        best_score = 100
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(board,True)
                board[i] = ' '
                best_score = min(score,best_score)

        return best_score

def play_game():

    print_board()

    while True:
        try:
            move = int(input("Enetr move (1-9) : ")) - 1

            if move < 0 or move > 8 or board[move] != ' ':
                print("invalid move.")
                continue

        except ValueError:
            print("Move must be a digit.")
            continue

        board[move] = 'X'
        print_board()
        
        if check_win('X'):
            print_board()
            print("Player X's is win.")
            break

        if ' ' not in board:
            print("Tie game.")
            break

        print("\n AI thinking........")

        best_score = -100
        best_move = 0
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(board,False)
                board[i] = ' '
                if score > best_score:
                    best_score = score
                    best_move = i

        board[best_move] = 'O'
        print_board()
        
        if check_win('O'):
            print("AI is win.")
            break

        if ' ' not in board:
            print("Tie game.")
            break
                

play_game()   
