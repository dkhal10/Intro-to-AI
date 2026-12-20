# Play against your Monte Carlo agent yourself (same loop as HW #4).
import game
import monteCarlo

while True:
    board = game.create()
    game.whoIsFirst(board)
    while not game.isFinished(board):
        if game.isHumTurn(board):
            game.inputMove(board)
        else:
            monteCarlo.inputMC(board)
    game.printState(board)
