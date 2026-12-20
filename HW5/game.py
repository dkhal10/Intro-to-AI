import copy

VIC = 10**20      # The value of a winning board (for max = the computer)
LOSS = -VIC       # The value of a losing board (for max)
TIE = 0           # The value of a tie
SIZE = 4          # The length of a winning sequence
COMPUTER = SIZE + 1  # Marks the computer's cells on the board (the MC agent)
HUMAN = 1         # Marks the human's cells on the board (or the baseline agent)

ROWS = 6
COLUMNS = 7

'''
The state of the game is represented by a list of 4 items (same as HW #4):
0. The game board - a matrix (list of lists) of ints. Empty cells = 0,
   the comp's cells = COMPUTER and the human's = HUMAN.
   Row 0 is the TOP row; pieces fall down to the highest row number.
1. The heuristic value of the state (VIC / LOSS / TIE when the game is over).
2. Whose turn it is: HUMAN or COMPUTER
3. Number of empty cells
'''


def create():
    # Returns an empty board. The human plays first.
    board = []
    for i in range(ROWS):
        board = board + [COLUMNS * [0]]
    return [board, 0.00001, HUMAN, ROWS * COLUMNS]


def value(s):
    # Returns the heuristic value of s
    return s[1]


def printState(s):
    # Prints the board, the column numbers (for input) and, if the game ended, who won.
    for r in range(ROWS):
        print("\n|", end="")
        for c in range(COLUMNS):
            if s[0][r][c] == COMPUTER:
                print("X|", end="")
            elif s[0][r][c] == HUMAN:
                print("O|", end="")
            else:
                print(" |", end="")
    print()
    for c in range(COLUMNS):
        print(" ", c, sep="", end="")
    print("\n")
    if value(s) == VIC:
        print("X (the computer) won!")
    elif value(s) == LOSS:
        print("O (the human) won!")
    elif value(s) == TIE:
        print("It's a TIE")


def isFinished(s):
    # Returns True iff the game ended
    return s[1] in [LOSS, VIC, TIE]


def isHumTurn(s):
    # Returns True iff it is the human's turn to play
    return s[2] == HUMAN


def whoIsFirst(s):
    # The user decides who plays first
    if input("Who plays first? 1-the computer / anything else-you : ").strip() == "1":
        s[2] = COMPUTER
    else:
        s[2] = HUMAN


def checkSeq(s, r1, c1, r2, c2):
    # r1, c1 are in the board. If r2,c2 not on board returns 0.
    # Checks the seq. from r1,c1 to r2,c2. If all X returns VIC. If all O returns LOSS.
    # If no Os returns 1. If no Xs returns -1. Otherwise returns 0.
    if r2 < 0 or c2 < 0 or r2 >= ROWS or c2 >= COLUMNS:
        return 0  # r2, c2 are illegal
    dr = (r2 - r1) // (SIZE - 1)  # the vertical step from cell to cell
    dc = (c2 - c1) // (SIZE - 1)  # the horizontal step from cell to cell
    sum = 0
    for i in range(SIZE):  # summing the values in the seq.
        sum += s[0][r1 + i * dr][c1 + i * dc]
    if sum == COMPUTER * SIZE:
        return VIC
    if sum == HUMAN * SIZE:
        return LOSS
    if sum > 0 and sum < COMPUTER:
        return -1
    if sum > 0 and sum % COMPUTER == 0:
        return 1
    return 0


def isLegal(s, c):
    # Returns True iff a piece can be dropped into column c
    return 0 <= c < COLUMNS and s[0][0][c] == 0


def legalMoves(s):
    # Returns a list of the columns that are not full
    return [c for c in range(COLUMNS) if s[0][0][c] == 0]


def makeMove(s, c):
    # Drops a piece (for the human or the computer) into column c,
    # switches turns and re-evaluates the heuristic value.
    # Assumes the move is legal (use isLegal / legalMoves).
    r = ROWS - 1
    while s[0][r][c] != 0:  # find the lowest empty cell in column c
        r -= 1
    s[0][r][c] = s[2]  # marks the board
    s[3] -= 1  # one less empty cell
    s[2] = COMPUTER + HUMAN - s[2]  # switches turns
    dr = [-SIZE + 1, -SIZE + 1, 0, SIZE - 1]  # the next lines compute the heuristic val.
    dc = [0, SIZE - 1, SIZE - 1, SIZE - 1]
    s[1] = 0.00001
    for row in range(ROWS):
        for col in range(COLUMNS):
            for i in range(len(dr)):
                t = checkSeq(s, row, col, row + dr[i], col + dc[i])
                if t in [LOSS, VIC]:
                    s[1] = t
                    return
                else:
                    s[1] += t
    if s[3] == 0:
        s[1] = TIE


def inputMove(s):
    # Reads, enforces legality and executes the user's move.
    printState(s)
    while True:
        move = input("Enter your next move (column 0-" + str(COLUMNS - 1) + "): ")
        if move.strip().isdigit() and isLegal(s, int(move)):
            makeMove(s, int(move))
            return
        print("Illegal move.")


def getNext(s):
    # Returns a list of the next states of s (one for each legal column)
    ns = []
    for c in legalMoves(s):
        tmp = copy.deepcopy(s)
        makeMove(tmp, c)
        ns += [tmp]
    return ns
