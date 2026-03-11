#!/usr/bin/env python3
"""Tetris piece placement simulator."""
import sys, random
PIECES={'I':[(0,0),(0,1),(0,2),(0,3)],'O':[(0,0),(0,1),(1,0),(1,1)],
        'T':[(0,0),(0,1),(0,2),(1,1)],'S':[(0,1),(0,2),(1,0),(1,1)],
        'Z':[(0,0),(0,1),(1,1),(1,2)],'L':[(0,0),(1,0),(2,0),(2,1)],
        'J':[(0,1),(1,1),(2,0),(2,1)]}
W,H=10,20
def new_board(): return [[0]*W for _ in range(H)]
def can_place(b,piece,r,c):
    return all(0<=r+dr<H and 0<=c+dc<W and b[r+dr][c+dc]==0 for dr,dc in piece)
def place(b,piece,r,c,val):
    for dr,dc in piece: b[r+dr][c+dc]=val
def drop(b,piece,col):
    for r in range(H):
        if not can_place(b,piece,r,col):
            if r==0: return False
            place(b,piece,r-1,col,1); return True
    place(b,piece,H-1-max(dr for dr,dc in piece),col,1); return True
def clear_lines(b):
    cleared=0
    for r in range(H-1,-1,-1):
        if all(b[r]): del b[r]; b.insert(0,[0]*W); cleared+=1
    return cleared
random.seed(42); b=new_board(); score=lines=0
for i in range(50):
    name=random.choice(list(PIECES.keys())); piece=PIECES[name]
    col=random.randint(0,W-1-max(dc for _,dc in piece))
    if not drop(b,piece,col): break
    l=clear_lines(b); lines+=l; score+=l*100+10
print(f"Tetris: {i+1} pieces, {lines} lines cleared, score={score}")
print("Board:")
for r in b[-10:]: print('  '+''.join('█' if c else '.' for c in r))
