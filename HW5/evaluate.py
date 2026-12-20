# Plays the Monte Carlo agent against the baseline agents and prints the win rates.
# Include this output in your submission.
import time
import game
import monteCarlo
import opponents

NUM_GAMES = 50       # games against each opponent (more is better if your computer is fast)
SHOW_BOARDS = False  # True prints the final board of every game

# NUM_GAMES = 5
# SHOW_BOARDS = False

def playGame(opponent, mcFirst):
    # Plays one game: MC agent = COMPUTER (X), opponent = HUMAN (O).
    # Returns the final state.
    board = game.create()
    if mcFirst:
        board[2] = game.COMPUTER
    while not game.isFinished(board):
        if game.isHumTurn(board):
            opponent(board)
        else:
            monteCarlo.inputMC(board)
    return board


def evaluate(name, opponent):
    wins = losses = ties = 0
    start = time.time()
    for i in range(NUM_GAMES):
        board = playGame(opponent, mcFirst=(i % 2 == 0))  # take turns going first
        if SHOW_BOARDS:
            game.printState(board)
        if game.value(board) == game.VIC:
            wins += 1
        elif game.value(board) == game.LOSS:
            losses += 1
        else:
            ties += 1
        print("  vs", name, "game", i + 1, "of", NUM_GAMES, "- MC wins so far:", wins)
    print("MC vs %s: %d wins, %d losses, %d ties  (win rate %.0f%%, %.0f s)"
          % (name, wins, losses, ties, 100 * wins / NUM_GAMES, time.time() - start))
    return wins, losses, ties


print("NUM_SIMULATIONS =", monteCarlo.NUM_SIMULATIONS)
results = {}
results["random"] = evaluate("random", opponents.inputRandom)
results["heuristic"] = evaluate("heuristic", opponents.inputHeuristic)
try:
    results["my heuristic"] = evaluate("my heuristic", opponents.inputMyHeuristic)
except NotImplementedError:
    print("Skipping 'my heuristic': inputMyHeuristic in opponents.py is not written yet")
# results = {}
# results["heuristic"] = evaluate("heuristic", opponents.inputHeuristic)
print("\n===== Results (%d games each, MC agent = X, NUM_SIMULATIONS = %d) ====="
      % (NUM_GAMES, monteCarlo.NUM_SIMULATIONS))
print("%-14s %5s %7s %5s %9s" % ("Opponent", "Wins", "Losses", "Ties", "Win rate"))
for name in results:
    w, l, t = results[name]
    note = "   (not graded)" if name == "my heuristic" else ""
    print("%-14s %5d %7d %5d %8.0f%%%s" % (name, w, l, t, 100 * w / NUM_GAMES, note))
