'''
HW #5 - your Monte Carlo agent. This is the ONLY file you need to change.
The MC agent plays the COMPUTER side (X), which is max:
game.value(s) == game.VIC means the MC agent won.
'''
import copy
import random
import game

NUM_SIMULATIONS = 100  # random games per column (also run 10 and 50 - see the directions)
# NUM_SIMULATIONS = 50
# NUM_SIMULATIONS = 10
def simulateGame(s):
    temp = copy.deepcopy(s)

    # Play random moves until the game ends
    while not game.isFinished(temp):
        col = random.choice(game.legalMoves(temp))
        game.makeMove(temp, col)

    if game.value(temp) == game.VIC:
        return 1
    elif game.value(temp) == game.TIE:
        return 0.5
    else:
        return 0
def inputMC(s):
    # TODO: replace this with a Monte Carlo strategy:
    #   for each legal column c:
    #       make a copy of s and play c on it (game.makeMove)
    #       play NUM_SIMULATIONS random games from there to the end
    #       record how often the computer wins
    #   play the column with the highest win rate on s
    #
    # Useful functions: copy.deepcopy, game.legalMoves, game.makeMove,
    #                   game.isFinished, game.value, random.choice
    #
    # For now the agent just plays a random legal column:
    # game.makeMove(s, random.choice(game.legalMoves(s)))
    legal = game.legalMoves(s)

    # Prioritize center columns when scores are equal
    legal.sort(key=lambda c: abs(c - 3))

    bestCol = legal[0]
    bestScore = -float("inf")

    # Evaluate every legal column
    for col in legal:
        temp = copy.deepcopy(s)
        game.makeMove(temp, col)

        score = 0

        # Simulate NUM_SIMULATIONS random games
        for i in range(NUM_SIMULATIONS):
            score += simulateGame(temp)

        # Calculate the average score
        score /= NUM_SIMULATIONS

        # Keep track of the best column
        if score > bestScore:
            bestScore = score
            bestCol = col
    game.makeMove(s, bestCol)


# Paste the outputs of evaluate.py with NUM_SIMULATIONS = 10 and = 50 here, as comments:
# Evaluation results with NUM_SIMULATIONS = 10:
# Opponent        Wins  Losses  Ties  Win rate
# random            45       5     0       90%
# heuristic         24      24     2       48%
# my heuristic      12      38     0       24%
#
# Runtime:
# Random: 23 seconds
# Heuristic: 24 seconds
# My heuristic: 22 seconds
# Total: 69 seconds

# Evaluation results with NUM_SIMULATIONS = 50:
# Opponent        Wins  Losses  Ties  Win rate
# random            48       2     0       96%
# heuristic         41       6     3       82%
# my heuristic      25      23     2       50%
#
# Runtime:
# Random: 94 seconds
# Heuristic: 111 seconds
# My heuristic: 129 seconds
# Total: 334 seconds


# Evaluation results with NUM_SIMULATIONS = 100:
# Opponent        Wins  Losses  Ties  Win rate
# random            50       0     0      100%
# heuristic         39       7     4       78%
# my heuristic      36      14     0       72%
#
# Runtime:
# Random: 192 seconds
# Heuristic: 235 seconds
# My heuristic: 345 seconds
# Total: 772 seconds
# Additional evaluation with NUM_SIMULATIONS = 100:
# Opponent        Wins  Losses  Ties  Win rate
# heuristic         42       6     2       84%
#
# Runtime: 223 seconds
#
# Combined heuristic results from both runs:
# Wins: 81
# Losses: 13
# Ties: 6
# Overall win rate: 81%




