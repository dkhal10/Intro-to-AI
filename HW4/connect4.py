import sys
import numpy as np
import random

try:
    from termcolor import colored
except ImportError:
    def colored(text, color):
        return text


# Global values

ROW_COUNT = 6
COLUMN_COUNT = 7

RED_CHAR = colored('X', 'red')
BLUE_CHAR = colored('O', 'blue')

EMPTY = 0
RED_INT = 1
BLUE_INT = 2


# calculate all 69 possible four-cell sequences once
windows = []

for r in range(ROW_COUNT):
    for c in range(COLUMN_COUNT):
        for dr, dc in [(0, 1), (1, 0), (1, 1), (1, -1)]:
            if 0 <= r + 3*dr < ROW_COUNT and 0 <= c + 3*dc < COLUMN_COUNT:
                windows.append([(r+i*dr, c+i*dc) for i in range(4)] )

# Original game functions

def create_board():
    """Create an empty board for a new game."""
    board = np.zeros((ROW_COUNT, COLUMN_COUNT), dtype=int)
    return board


def drop_chip(board, row, col, chip):
    """Place a chip in a specified position."""
    board[row][col] = chip


def is_valid_location(board, col):
    """Check whether a column has room for another chip."""
    return board[ROW_COUNT - 1][col] == 0


def get_next_open_row(board, col):
    """Return the lowest empty row in a column."""
    for r in range(ROW_COUNT):
        if board[r][col] == 0:
            return r


def print_board(board):
    """Display the current board."""
    print(" 1 2 3 4 5 6 7 \n" "|" + np.array2string(np.flip(board, 0))
          .replace("[", "").replace("]", "").replace(" ", "|")
          .replace("0", "_").replace("1", RED_CHAR)
          .replace("2", BLUE_CHAR).replace("\n", "|\n") + "|")


def game_is_won(board, chip):
    """Check whether a player has four chips in a row."""
    for window in windows:
        count = 0

        for r, c in window:
            if board[r][c] == chip:
                count += 1

        if count == 4:
            return True

    return False


def get_valid_locations(board):
    valid_locations = []

    for col in range(COLUMN_COUNT):
        if is_valid_location(board, col):
            valid_locations.append(col)

    return valid_locations

def MoveRandom(board, color):
    valid_locations = get_valid_locations(board)
    column = random.choice(valid_locations)
    row = get_next_open_row(board, column)
    drop_chip(board, row, column, color)

# Heuristic board evaluation

def evaluate_board(board, color):

    opponent = RED_INT if color == BLUE_INT else BLUE_INT

    score = 0
    weights = [0, 1, 8, 40, 100000]

    own_threats = set()
    opponent_threats = set()

    # Examine all possible four-cell sequences.
    for window in windows:

        own = 0
        other = 0
        empty = []

        for r, c in window:

            if board[r][c] == color:
                own += 1

            elif board[r][c] == opponent:
                other += 1

            else:
                empty.append((r, c))
        if other == 0:
            score += weights[own]
        if own == 0:
            score -= weights[other]
        if len(empty) == 1:

            r, c = empty[0]
            if get_next_open_row(board, c) == r:

                if own == 3:
                    own_threats.add(c)

                if other == 3:
                    opponent_threats.add(c)

    # Prioritize the center column
    for r in range(ROW_COUNT):

        if board[r][3] == color:
            score += 3

        elif board[r][3] == opponent:
            score -= 3
    score += 80 * len(own_threats)
    score -= 80 * len(opponent_threats)

    if len(own_threats) >= 2:
        score += 250

    if len(opponent_threats) >= 2:
        score -= 250

    return score


# Minimax with Alpha-Beta pruning

def minimax(board, depth, alpha, beta, maximizing, color):

    opponent = RED_INT if color == BLUE_INT else BLUE_INT

    # Check terminal states before evaluating the heuristic.
    if game_is_won(board, color):
        return None, 1000000 + depth

    if game_is_won(board, opponent):
        return None, -1000000 - depth

    valid = get_valid_locations(board)
    if not valid:
        return None, 0
    if depth == 0:
        # return evaluate_board(board,color)
        return None, evaluate_board(board, color)

    # Search center columns first to improve Alpha-Beta pruning.
    valid.sort(key=lambda c: abs(c - 3))

    best_column = valid[0]

    best_score = (
        -float('inf') if maximizing else float('inf')
    )

    chip = color if maximizing else opponent

    # Simulate every possible move.
    for col in valid:
        temp = board.copy()
        row = get_next_open_row(temp, col)
        drop_chip(temp, row, col, chip)
        _, score = minimax(temp,depth - 1,alpha, beta,not maximizing, color)
        if maximizing:
            if score > best_score:
                # print(best_score)
                best_column = col
                best_score = score

            alpha = max(alpha, best_score)
        else:
            if score < best_score:
                best_column = col
                best_score = score

            beta = min(beta, best_score)
        # Stop exploring branches that cannot improve the decision.
        # if beta>=alpha:
        #     break
        if alpha >= beta:
            break

    return best_column, best_score

# agent with alpha beta

def MoveSmart(board, color, depth=4):

    # Use Minimax to determine the best available column.
    col, _ = minimax( board,depth, -float('inf'),float('inf'), True, color)

    # Execute the selected move on the actual board.
    if col is not None:
        row = get_next_open_row(board, col)
        drop_chip(board, row, col, color)

# Automated testing against the random agent

def test_agent(games=100, depth=4):
    wins = 0
    losses = 0
    draws = 0
    random.seed(42)

    for game in range(games):

        board = create_board()
        color = BLUE_INT if game % 2 == 0 else RED_INT
        # while get_valid_locations(board):
        #     color = RED_INT if color == BLUE_INT else BLUE_INT

        while get_valid_locations(board):
            if color == BLUE_INT:
                MoveSmart(board, color, depth)
            else:
                MoveRandom(board, color)
            if game_is_won(board, color):
                if color == BLUE_INT:
                    wins += 1
                else:
                    losses += 1
                break
            color = RED_INT if color == BLUE_INT else BLUE_INT

        else:
            draws += 1
    print(f"Games: {games}")
    print(f"Wins: {wins}")
    print(f"Losses: {losses}")
    print(f"Draws: {draws}")
    print(f"Win rate: {100*wins/games:.1f}%")


# Main execution of the game

# # # # # # # # main execution of the game # # # # # # # #

turn = 0
# test_agent(100, 4)
# test_agent(100, 1)
# test_agent(100, 2)
# test_agent(100, 4)

board = create_board()
print_board(board)
game_over = False

while not game_over:
    if turn % 2 == 0:
        col = int(input("RED please choose a column(1-7): "))
        while col > 7 or col < 1:
            col = int(input("Invalid column, pick a valid one: "))
        while not is_valid_location(board, col - 1):
            col = int(input("Column is full. pick another one..."))
        col -= 1

        row = get_next_open_row(board, col)
        drop_chip(board, row, col, RED_INT)

    if turn % 2 == 1 and not game_over:
        MoveSmart(board, BLUE_INT)

    print_board(board)

    if game_is_won(board, RED_INT):
        game_over = True
        print(colored("Red wins!", 'red'))
    if game_is_won(board, BLUE_INT):
        game_over = True
        print(colored("Blue wins!", 'blue'))
    if len(get_valid_locations(board)) == 0 and not game_over:
        game_over = True
        print(colored("Draw!", 'blue'))
    turn += 1