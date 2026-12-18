board=["0","1","2",
       "3","4","5",
       "6","7","8"]

winning_combinations=(
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
)

players={
    "X":"player-1",
    "O":"player-2"
}
occupied=set()


def make_move(symbol):
    while True:
        position=input(f"{players[symbol]} ({symbol}), choose a position between(0-8):")

        if not position.isdigit():
            print("Please provide with an valid input")
            continue
        position=int(position)

        if position <0 or position >8:
            print("Enter a number between (0-8)")
            continue
        if position in occupied:
            print("This position has been already occupied")
            continue
        board[position] = symbol
        occupied.add(position)
        break

def check_winner(symbol):
    for combinations in winning_combinations:
        if all(board[position] == symbol for position in combinations):
            return True
    return False
    
def display_board():
    print()
    print(board[0],"|",board[1],"|",board[2],"|")
    print("------------")
    print(board[3],"|",board[4],"|",board[5],"|")
    print("------------")
    print(board[6],"|",board[7],"|",board[8],"|")

print("Welcome to tic-tac-toe Game")
current_player="X"

while True:
    display_board()
    make_move(current_player)

    if check_winner(current_player):
        display_board()
        print(players[current_player],"wins!!")
        break

    if len(occupied)==9:
        display_board()
        print("Its a DRAW")
        break

    current_player="O" if current_player=="X" else "X"
print("Thanks for playing tic-tac-toe")