# X-O in the Terminal

A two-player tic-tac-toe game that runs in the terminal. Written in Python, no third-party packages.

## Run it

python player.py

## What it does

- Two players enter a name and pick a single letter as their symbol.
- Board positions are numbered 1 to 9.
- Bad input never crashes the game: names must be letters, symbols must be one letter, moves must be 1 to 9, and a cell that is already taken is refused.
- It checks all 8 winning lines (3 rows, 3 columns, 2 diagonals) and detects a draw when the board fills up.
- The start menu and the end-of-game menu both offer a restart or a quit.

## How it is put together

Player: holds a name and a symbol, and validates both.
Menu: draws the start menu and the restart menu.
Board: keeps the grid, prints it, and rejects moves that are out of range or on a taken cell.
Game: runs the loop, switches turns, and checks for a win or a draw.

## Requirements

Python 3.
