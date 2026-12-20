'''
The baseline agents your Monte Carlo agent is tested against.
All of them play the HUMAN side (O).
Do not change inputRandom or inputHeuristic. Write your own heuristic
in inputMyHeuristic at the bottom of this file.
'''
import copy
import random
import game


def inputRandom(s):
    # The "stupid" agent: if it can win in one move it does,
    # otherwise it plays a random legal column.
    for c in game.legalMoves(s):
        tmp = copy.deepcopy(s)
        game.makeMove(tmp, c)
        if game.value(tmp) == game.LOSS:  # a LOSS for the computer is a win for this agent
            game.makeMove(s, c)
            return
    game.makeMove(s, random.choice(game.legalMoves(s)))


def inputHeuristic(s):
    # The simple heuristic agent: looks one move ahead and plays the column
    # that gives the lowest heuristic value (this agent is min, so a win = LOSS
    # is always chosen when available).
    bestVal = float("inf")
    bestCol = None
    for c in game.legalMoves(s):
        tmp = copy.deepcopy(s)
        game.makeMove(tmp, c)
        if game.value(tmp) < bestVal:
            bestVal = game.value(tmp)
            bestCol = c
    game.makeMove(s, bestCol)



# Calculate all 69 possible four-cell sequences once.
windows = []

for r in range(game.ROWS):
    for c in range(game.COLUMNS):
        for dr, dc in [(0, 1), (1, 0), (1, 1), (1, -1)]:
            if (0 <= r + 3*dr < game.ROWS
                    and 0 <= c + 3*dc < game.COLUMNS):
                windows.append([
                    (r+i*dr, c+i*dc) for i in range(4)
                ])


def get_next_open_row(board, col):
    # Row 0 is now the top of the board.
    for r in range(game.ROWS - 1, -1, -1):
        if board[r][col] == 0:
            return r

    return None


def evaluate_board(board, color):

    opponent = (
        game.HUMAN if color == game.COMPUTER
        else game.COMPUTER
    )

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

        # Check whether a winning threat is playable.
        if len(empty) == 1:

            r, c = empty[0]

            if get_next_open_row(board, c) == r:

                if own == 3:
                    own_threats.add(c)

                if other == 3:
                    opponent_threats.add(c)

    # Prioritize the center column.
    for r in range(game.ROWS):

        if board[r][3] == color:
            score += 3

        elif board[r][3] == opponent:
            score -= 3

    score += 80 * len(own_threats)
    score -= 80 * len(opponent_threats)

    # Reward multiple winning threats.
    if len(own_threats) >= 2:
        score += 250

    if len(opponent_threats) >= 2:
        score -= 250

    return score


def inputMyHeuristic(s):
      # TODO: put the heuristic from your HW #4 agent here (the heuristic only:
    # no Alpha-Beta and no deeper search - look one move ahead, like inputHeuristic).
    # Remember:
    #   - this agent plays O (HUMAN), which is min, so choose the column
    #     that is best for O, not for X
    #   - the state is [board, value, turn, emptyCells] and row 0 of the board
    #     is the TOP row, so adapt your HW #4 code to this format
    #   - only play legal columns (game.legalMoves(s)) and make the move with
    #     game.makeMove(s, c)
    # Until you write it, evaluate.py skips this opponent.
    # raise NotImplementedError("inputMyHeuristic is not written yet")

    legal = game.legalMoves(s)
    legal.sort(key=lambda c: abs(c - 3))
    bestVal = float("inf")
    bestCol = legal[0]

    # Look only one move ahead.
    for c in legal:

        tmp = copy.deepcopy(s)
        game.makeMove(tmp, c)

        # Check terminal states.
        if game.isFinished(tmp):
            score = game.value(tmp)
        else:
            score = evaluate_board(tmp[0], game.COMPUTER)

        if score < bestVal:
            bestVal = score
            bestCol = c

    # Execute the best move.
    game.makeMove(s, bestCol)

