# Sudoku Solver using Backtracking

# Step 1: Define the Sudoku puzzle
# 0 represents an empty cell

grid = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]


# Step 2: Print the Sudoku grid
def print_grid():
    for row in grid:
        print(" ".join(str(num) for num in row))


# Step 3: Find an empty cell
def find_empty():
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None


# Step 4: Check Sudoku constraints
def is_valid(num, row, col):

    # Check row constraint
    for j in range(9):
        if grid[row][j] == num:
            return False

    # Check column constraint
    for i in range(9):
        if grid[i][col] == num:
            return False

    # Check 3x3 box constraint
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if grid[i][j] == num:
                return False

    return True


# Step 5: Solve Sudoku using Backtracking
def solve_sudoku():

    empty = find_empty()

    # If no empty cell exists, puzzle is solved
    if empty is None:
        return True

    row, col = empty

    # Try numbers from 1 to 9
    for num in range(1, 10):

        if is_valid(num, row, col):

            # Place the number
            grid[row][col] = num

            # Recursively solve remaining cells
            if solve_sudoku():
                return True

            # Backtrack if no solution is found
            grid[row][col] = 0

    return False


# Step 6: Display the result
print("Original Sudoku:")
print_grid()

if solve_sudoku():
    print("\nSolved Sudoku:")
    print_grid()
else:
    print("\nNo solution exists.")