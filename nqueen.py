# N-Queens Problem using Backtracking

N = 4

board = [[0 for i in range(N)] for j in range(N)]

# Function to check safe position
def isSafe(row, col):

    # Check left side of row
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check upper diagonal
    i = row
    j = col

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower diagonal
    i = row
    j = col

    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


# Backtracking function
def solve(col):

    # All queens placed
    if col >= N:
        return True

    # Try every row
    for i in range(N):

        if isSafe(i, col):

            # Place queen
            board[i][col] = 1

            # Recursive call
            if solve(col + 1):
                return True

            # Backtracking
            board[i][col] = 0

    return False


# Main
if solve(0):

    print("Solution Found:\n")

    for i in range(N):
        for j in range(N):
            print(board[i][j], end=" ")
        print()

else:
    print("No Solution")