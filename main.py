import random
import json

board = [
    ["-", "-", "-"],
    ["-", "-", "-"],
    ["-", "-", "-"]
]

def printBoard(board):
    boardString = ""
    for row in board:
        for item in row:
            boardString += (item + " ")
        boardString += "\n"
    print("Tic Tac Toe")
    print(boardString)

def userName():
    name = ""
    running = True
    while(running):
        name = input("What is your name?\n: ")
        name = str(name)
        if (len(name) >= 3):
            running = False
    print("\n\n")
    return name

def checkBoard(board, row_column):
    # Checks board if row & column aren't taken.
    row = row_column[0]
    column = row_column[1]
    if (board[row][column] == "-"):
        # If it is available.
        return True
        pass
    else:
        # If it is not available.
        return False

def checkWin(board):
    # Check board for any winners.
    
    # Check horizontally.
    for row in board:
        match = ((row[0] == row[1]) and (row[1] == row[2])) and (row[0] != "-")
        if (match):
            return row[0]

    # Check vertically.
    for i in range(3):
        match = ((board[0][i] == board[1][i]) and (board[1][i] == board[2][i])) and (board[0][i] != "-")
        if (match):
           return board[0][i]

    # Check diagonally.
    match_one = ((board[0][0] == board[1][1]) and (board[1][1] == board[2][2])) and (board[0][0] != "-")
    match_two = ((board[2][0] == board[1][1]) and (board[1][1] == board[0][2])) and (board[2][0] != "-")
    if (match_one):
        return board[0][0]
    elif (match_two):
        return board[2][0]
        
    return False

def checkFull(board):
    for row in board:
        for column in row:
            if (column == "-"):
                return False
    return True

def choice(board):
    running = True
    row = -1
    column = -1
    while (running):
        row = input("Select a row (1-3): ")
        column = input("Select a column (1-3): ")
        try: 
            row = int(row) - 1
            column = int(column) - 1
            inRange = ((row >= 0) and (row <= 2)) and ((column >= 0) and (column <= 2))
            if (inRange and checkBoard(board, (row, column))):
                running = False
            else:
                print("Try again.")
        except Exception:
            print("Error")
    return (row, column)


def winNextMove(board, sign):
    for row in range(3):
        for column in range(3):
            if (board[row][column] == "-"):
                board[row][column] = sign 
                if (checkWin(board)):
                    board[row][column] = "-"
                    return (row, column)
                board[row][column] = "-"
    return False

def cornerAvailable(board):
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    for corner in corners:
        a, b = corner
        if (board[a][b] == "-"):
            return corner
    return False

def sideAvailable(board):
    sides = [(0, 1), (1, 0), (1, 2), (2, 1)]
    for side in sides:
        a, b = side
        if (board[a][b] == "-"):
            return side
    return False

def computer_choice(board):
    # Can the Computer win in the next move?
    computerWinsNext = winNextMove(board, "o")
    humanWinsNext = winNextMove(board, "x")
    center = (board[1][1] == "-")
    corner = cornerAvailable(board)
    side = sideAvailable(board)

    if (computerWinsNext):
        print("computer wins next")
        return computerWinsNext
    elif (humanWinsNext):
        print("human wins next")
        return humanWinsNext
    elif (center):
        print("center")
        return (1, 1)
    elif (corner):
        print("corner")
        return corner
    else:
        if (side):
            print("side")
            return side


def main():
    playerOne = userName()
    playerTwo = "Computer"
    turn = playerOne
    printBoard(board)
    running = True
    while(running):
        if (turn == playerOne):
            # Player One's turn
            print(f'{playerOne}\'s Turn: \n')
            row, column = choice(board)
            board[row][column] = "x"
            printBoard(board)
            turn = playerTwo
        else:
            # Computer's turn
            print("Computer's Turn: \n")
            row, column = computer_choice(board)
            board[row][column] = "o"
            printBoard(board)
            turn = playerOne

        won = checkWin(board)
        if (won):
            running = False
            if (won == "x"):
                print(f'{playerOne} won!!')
            else:
                print(f'{playerTwo} won!!')
            printBoard(board)
        elif (checkFull(board)):
            print("It is a tie!")
            running = False

main()