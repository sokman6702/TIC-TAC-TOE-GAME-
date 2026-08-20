def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("----------")


def check_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range (3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

        #for diagonals of the game
        if all(board[i][i] == player for i in  range(3)):
            return True
        if all(board[i][2-i] == player for i in range (3)):
            return True
        return False

def tic_tac():
    board = [[" " for _ in range(3)] for _ in range(3)]
    players = ["X", "O"]
    current = 0

    while True:
        print_board(board) 
        print(f"players{players[current]}, enter row and column (1-3) separate by space:")
        row , col = map(int, input().split())
        row -= 1; col-= 1

        if board[row][col] != " ":
            print("Cell already taken ! Try Again.")
            continue
        board[row][col] = players[current]

        if check_winner(board, players[current]):
            print_board(board)
            print(f"Player {players[current]}  You WON 🏆")
            break
        if all(cell != " " for row in board for cell in row ):
            print_board(board)
            print("it is a draw  🤝 ")
            break

        current = 1-current

    choice = input("Play again (y/n): ").lower()
    if choice == 'y':
        tic_tac
if __name__ == "__main__":
    tic_tac()
        

"""START
  ↓
Create empty board
  ↓
Player X's turn
  ↓
Ask for row + column
  ↓
Is input valid?
  ↓
Is cell empty?
  ↓
Place X
  ↓
Did X win?
  ├── YES → X WINS 🏆
  │
  └── NO
       ↓
   Is board full?
       ├── YES → DRAW 🤝
       │
       └── NO
            ↓
       Switch to O
            ↓
       Repeat game      
       
       """  
















        