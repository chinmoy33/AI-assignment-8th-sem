import math

# Create board
board = [' ' for _ in range(9)]

# ----------------------------
# Display Board
# ----------------------------
def print_board():
    print("\n")
    for i in range(3):
        print(" {} | {} | {} ".format(
            board[i*3],
            board[i*3+1],
            board[i*3+2]
        ))
        if i < 2:
            print("---+---+---")
    print("\n")

# ----------------------------
# Check Winner
# ----------------------------
def check_winner(b, player):

    win_positions = [
        [0,1,2],[3,4,5],[6,7,8],   # rows
        [0,3,6],[1,4,7],[2,5,8],   # cols
        [0,4,8],[2,4,6]            # diagonals
    ]

    for pos in win_positions:
        if all(b[i] == player for i in pos):
            return True

    return False

# ----------------------------
# Check Draw
# ----------------------------
def is_draw(b):
    return ' ' not in b

# ----------------------------
# Minimax Algorithm
# ----------------------------
def minimax(b, depth, is_maximizing):

    if check_winner(b, 'O'):
        return 1

    if check_winner(b, 'X'):
        return -1

    if is_draw(b):
        return 0

    if is_maximizing:

        best_score = -math.inf

        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'

                score = minimax(b, depth+1, False)

                b[i] = ' '

                best_score = max(score, best_score)

        return best_score

    else:

        best_score = math.inf

        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'

                score = minimax(b, depth+1, True)

                b[i] = ' '

                best_score = min(score, best_score)

        return best_score

# ----------------------------
# Best Move for AI
# ----------------------------
def ai_move():

    best_score = -math.inf
    move = -1

    for i in range(9):

        if board[i] == ' ':

            board[i] = 'O'

            score = minimax(board, 0, False)

            board[i] = ' '

            if score > best_score:
                best_score = score
                move = i

    board[move] = 'O'

# ----------------------------
# Human Move
# ----------------------------
def human_move():

    while True:

        try:
            pos = int(input("Enter position (1-9): ")) - 1

            if pos < 0 or pos > 8:
                print("Invalid position!")
                continue

            if board[pos] != ' ':
                print("Cell already occupied!")
                continue

            board[pos] = 'X'
            break

        except:
            print("Enter a valid number!")

# ----------------------------
# Position Guide
# ----------------------------
def show_positions():

    print("Board Positions\n")

    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    print()

# ----------------------------
# Main Game Loop
# ----------------------------
def play_game():

    show_positions()

    while True:

        print_board()

        # Human Turn
        human_move()

        print_board()

        if check_winner(board, 'X'):
            print("You Win!")
            break

        if is_draw(board):
            print("Draw!")
            break

        # AI Turn
        print("AI is thinking...")

        ai_move()

        print_board()

        if check_winner(board, 'O'):
            print("AI Wins!")
            break

        if is_draw(board):
            print("Draw!")
            break

play_game()