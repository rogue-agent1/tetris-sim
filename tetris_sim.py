import argparse, random

PIECES = {
    "I": [(0,0),(0,1),(0,2),(0,3)],
    "O": [(0,0),(0,1),(1,0),(1,1)],
    "T": [(0,0),(0,1),(0,2),(1,1)],
    "S": [(0,1),(0,2),(1,0),(1,1)],
    "Z": [(0,0),(0,1),(1,1),(1,2)],
    "L": [(0,0),(0,1),(0,2),(1,0)],
    "J": [(0,0),(0,1),(0,2),(1,2)],
}

def make_board(w=10, h=20): return [[0]*w for _ in range(h)]

def fits(board, piece, r, c):
    h, w = len(board), len(board[0])
    for dr, dc in piece:
        nr, nc = r+dr, c+dc
        if not (0<=nr<h and 0<=nc<w) or board[nr][nc]: return False
    return True

def place(board, piece, r, c):
    for dr, dc in piece: board[r+dr][c+dc] = 1

def clear_lines(board):
    w = len(board[0])
    cleared = 0
    board[:] = [row for row in board if any(c == 0 for c in row)]
    cleared = len(board[0:0]) if False else 0
    while len(board) < 20:
        board.insert(0, [0]*w)
        cleared += 1
    return cleared

def sim(steps=50, seed=42):
    random.seed(seed)
    board = make_board()
    score, lines = 0, 0
    names = list(PIECES.keys())
    for _ in range(steps):
        name = random.choice(names)
        piece = PIECES[name]
        c = random.randint(0, 9 - max(dc for _, dc in piece))
        r = 0
        while fits(board, piece, r+1, c): r += 1
        if not fits(board, piece, r, c): break
        place(board, piece, r, c)
        old_len = len([row for row in board if all(c == 1 for c in row)])
        board[:] = [row for row in board if not all(c == 1 for c in row)]
        cleared = old_len
        while len(board) < 20: board.insert(0, [0]*10)
        lines += cleared
        score += [0, 100, 300, 500, 800][min(cleared, 4)]
    return board, score, lines

def display(board):
    for row in board:
        print("|" + "".join("█" if c else " " for c in row) + "|")
    print("+" + "-"*len(board[0]) + "+")

def main():
    p = argparse.ArgumentParser(description="Tetris simulation")
    p.add_argument("-n", "--pieces", type=int, default=50)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    board, score, lines = sim(args.pieces, args.seed)
    display(board)
    print(f"Score: {score}, Lines: {lines}")

if __name__ == "__main__":
    main()
