# Print board nicely
def print_board(board):

    for row in range(9):

        if row % 3 == 0 and row != 0:
            print("-" * 21)

        for col in range(9):

            if col % 3 == 0 and col != 0:
                print("|", end=" ")

            print(board[row][col], end=" ")

        print()

# Find empty cell
def find_empty(board):

    for row in range(9):
        for col in range(9):

            if board[row][col] == 0:
                return (row, col)

    return None

# Check valid move
def is_valid(board, num, position):

    row, col = position

    # Row check
    for i in range(9):

        if board[row][i] == num and i != col:
            return False

    # Column check
    for i in range(9):

        if board[i][col] == num and i != row:
            return False

    # 3x3 box check
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):

            if board[i][j] == num and (i, j) != position:
                return False

    return True

# Solve Sudoku
def solve(board):

    empty = find_empty(board)

    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):

        if is_valid(board, num, (row, col)):

            board[row][col] = num

            if solve(board):
                return True

            # Backtrack
            board[row][col] = 0

    return False

# USER INPUT

print("\n🧩 Enter Sudoku Row by Row")
print("Use 0 for empty spaces.\n")

board = []

for i in range(9):

    row = input(f"Enter row {i+1} (9 numbers without spaces): ")

    board.append([int(num) for num in row])

print("\n📌 ORIGINAL SUDOKU\n")
print_board(board)

# Solve
if solve(board):

    print("\n✅ SOLVED SUDOKU\n")
    print_board(board)

else:
    print("\n❌ No solution exists.")