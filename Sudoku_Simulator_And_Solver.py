import tkinter as tk
import random

SIZE = 400
CELL = SIZE // 9
CLUES = 40

root = tk.Tk()
root.title("Sudoku Solver Simulation")
root.configure(bg="white")

frame = tk.Frame(root, bg="white")
frame.pack(padx=20, pady=10)

# -------- Titles --------
title_frame = tk.Frame(frame, bg="white")
title_frame.pack()

tk.Label(title_frame, text="Full Solution",
         bg="white", font=("Arial", 14)).pack(side="left", padx=140)

tk.Label(title_frame, text="Puzzle Being Solved",
         bg="white", font=("Arial", 14)).pack(side="left", padx=100)

# -------- Canvases --------
canvas_frame = tk.Frame(frame, bg="white")
canvas_frame.pack()

canvas_solution = tk.Canvas(canvas_frame, width=SIZE, height=SIZE, bg="white")
canvas_solution.pack(side="left", padx=20)

canvas_puzzle = tk.Canvas(canvas_frame, width=SIZE, height=SIZE, bg="white")
canvas_puzzle.pack(side="left", padx=20)

# -------- Sudoku Logic --------
def valid(board, r, c, n):
    for i in range(9):
        if board[r][i] == n or board[i][c] == n:
            return False
    br, bc = 3*(r//3), 3*(c//3)
    for i in range(br, br+3):
        for j in range(bc, bc+3):
            if board[i][j] == n:
                return False
    return True

def fill_board(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                nums = list(range(1,10))
                random.shuffle(nums)
                for n in nums:
                    if valid(board, r, c, n):
                        board[r][c] = n
                        if fill_board(board):
                            return True
                        board[r][c] = 0
                return False
    return True

def generate_solution():
    board = [[0]*9 for _ in range(9)]
    fill_board(board)
    return board

def make_puzzle(solution):
    puzzle = [row[:] for row in solution]
    cells = [(r,c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    for _ in range(81 - CLUES):
        r, c = cells.pop()
        puzzle[r][c] = 0

    return puzzle

# -------- Drawing --------
def draw_grid(canvas):
    for i in range(10):
        w = 4 if i % 3 == 0 else 1
        canvas.create_line(i*CELL, 0, i*CELL, SIZE, width=w)
        canvas.create_line(0, i*CELL, SIZE, i*CELL, width=w)
    canvas.create_rectangle(0, 0, SIZE, SIZE, width=4)

def draw_numbers(canvas, board):
    canvas.delete("num")
    for r in range(9):
        for c in range(9):
            if board[r][c] != 0:
                canvas.create_text(
                    c*CELL + CELL//2,
                    r*CELL + CELL//2,
                    text=str(board[r][c]),
                    font=("Arial", 18),
                    tags="num"
                )

def highlight(canvas, r, c):
    canvas.delete("hl")
    canvas.create_rectangle(
        c*CELL, r*CELL,
        (c+1)*CELL, (r+1)*CELL,
        fill="lightblue",
        tags="hl"
    )

# -------- Generate Boards --------
solution = generate_solution()
puzzle = make_puzzle(solution)

draw_grid(canvas_solution)
draw_grid(canvas_puzzle)

draw_numbers(canvas_solution, solution)
draw_numbers(canvas_puzzle, puzzle)

# -------- Animated Solver --------
def solve(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                for n in range(1,10):
                    if valid(board, r, c, n):
                        board[r][c] = n
                        highlight(canvas_puzzle, r, c)
                        draw_numbers(canvas_puzzle, board)
                        root.update()
                        root.after(50)

                        if solve(board):
                            return True

                        board[r][c] = 0
                        draw_numbers(canvas_puzzle, board)
                        root.update()
                        root.after(50)
                return False
    return True

# -------- Start Solving --------
root.after(500, lambda: solve(puzzle))

root.mainloop()
