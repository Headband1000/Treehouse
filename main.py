import random
import json

board = [
    ["-", "-", "-"],
    ["-", "-", "-"],
    ["-", "-", "-"]
]

def printBoard(board):
    # Function prints out tic tac toe board
    boardString = ""
    for row in board:
        for item in row:
            boardString += (item + " ")
        boardString += "\n"
    print("Tic Tac Toe")
    print(boardString)

def userName():
    # Function gets & returns player's username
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
    # Function checks board if row & column aren't taken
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
    # Check if board is completely filled with x's and o's
    for row in board:
        for column in row:
            if (column == "-"):
                return False
    return True

def choice(board):
    # Function get's player's choice.
    running = True
    row = -1
    column = -1
    while (running):
        row = input("Select a row (1-3): ")
        column = input("Select a column (1-3): ")
        # Ask player to pick a column and row to place x or o
        try: 
            row = int(row) - 1
            column = int(column) - 1
            # Try to convert player input into integers
            inRange = ((row >= 0) and (row <= 2)) and ((column >= 0) and (column <= 2))
            if (inRange and checkBoard(board, (row, column))):
                # If selected row & column exist & aren't already taken
                running = False
                # End the infinite loop (quit asking for row & column)
            else:
                # Otherwise, don't end the infinite loop (keep asking for row & column)
                print("Try again.")
                # Tell player to try again
        except Exception:
            print("Error")
    return (row, column)
    # After done getting player input, return it


def winNextMove(board, sign):
    # Function determines if the entity can win in one move.
    for row in range(3):
        # Looping through every row.
        for column in range(3):
            # Looping through every column
            if (board[row][column] == "-"):
                # If the current row and column is available to fill
                board[row][column] = sign 
                # Temporarily filling row & column with entity's sign
                if (checkWin(board)):
                    # If it constitutes a win.
                    board[row][column] = "-"
                    # Make row & column available again.
                    return (row, column)
                    # Return move (row & column) that will help entity win in next move.
                board[row][column] = "-"
                # If it doesn't constitute a win, make row & column available again
    return False
    # If there is no winning in next move, return False

def cornerAvailable(board):
    # Function tells AI if corner of tic tac toe board is available
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    # All corners that exist on tic tac toe board
    for corner in corners:
        # Loop throught all corners in existence.
        a, b = corner
        if (board[a][b] == "-"):
            # If current corner is available to take.
            return corner
        # Return row & column of corner
    return False
    # If no corner is available to take, return False.

def sideAvailable(board):
    # Function tells AI if the row & column of each side are available.
    sides = [(0, 1), (1, 0), (1, 2), (2, 1)]
    # All sides in existence.
    for side in sides:
        # Loop through every side in existence.
        a, b = side
        if (board[a][b] == "-"):
            # If current side is available to take.
            return side
            # Return side (row & column) to take.
    return False
    # If no side is available to take, return False

def computer_choice(board):
    # Function instructs computer which square in board to take.
    computerWinsNext = winNextMove(board, "o")
    # Can the Computer win in the next move?
    humanWinsNext = winNextMove(board, "x")
    # Can human win in the next move?
    center = (board[1][1] == "-")
    corner = cornerAvailable(board)
    side = sideAvailable(board)
    # Check if center, corner, and side are available for AI to take

    if (computerWinsNext):
        # If computer can win in next move:
        return computerWinsNext
        # Return row & column computer should take to win.
    elif (humanWinsNext):
        # If human can win in next move:
        return humanWinsNext
        # Return row & column computer should take to avoid losing
    elif (center):
        # If center is available for computer to take:
        print("center")
        return (1, 1)
        # Return row & column computer should take to take center.
    elif (corner):
        # If any corner is available for computer to take:
        print("corner")
        return corner
        # Return row & column computer should take to take corner.
    else:
        # Otherwise:
        if (side):
            # If any side is available for computer to take:
            print("side")
            return side
            # Return row & column computer should take to take side.


def main():
    # Main function that starts the game.
    playerOne = userName()
    # Get player's username
    playerTwo = "Computer"
    turn = playerOne
    printBoard(board)
    running = True
    while(running):
        # Infinite loop
        if (turn == playerOne):
            # If it's the human's turn:
            print(f'{playerOne}\'s Turn: \n')
            # Tell player it's his turn
            row, column = choice(board)
            board[row][column] = "x"
            # Get player to pick a square on tic tac board and fill it
            printBoard(board)
            # Display tic tac toe board
            turn = playerTwo
            # It's now the computer's turn
        else:
            # Computer's turn
            print("Computer's Turn: \n")
            # Anounce that it's now the computer's turn
            row, column = computer_choice(board)
            board[row][column] = "o"
            # Computer picks a square on board to fill
            printBoard(board)
            # Display tic tac toe board
            turn = playerOne
            # It's now the human's turn

        won = checkWin(board)
        # Check if anyone won
        if (won):
            # If someone won the game
            running = False
            # Cancel the infinite loop
            if (won == "x"):
                # If the human won:
                print(f'{playerOne} won!!')
                # Announce that the human won
            else:
                # If the computer won
                print(f'{playerTwo} won!!')
                # Announce that the computer won.
            printBoard(board)
            # Display the tic tac toe board
        elif (checkFull(board)):
            # If no one won and there aren't any squares available on board:
            print("It is a tie!")
            # Announce it's a tie.
            running = False
            # Cancel the infinite loop

main()
# Call the main loop.