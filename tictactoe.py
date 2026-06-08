"""
Tic-Tac-Toe with an Intelligent Adversary
==========================================
A Python-based Tic-Tac-Toe game featuring:
  - Local two-player mode
  - Single-player mode with an unbeatable AI (Minimax algorithm)
  - Score tracking across rounds
  - Robust input validation
"""

import os
import sys


# ──────────────────────────────────────────
#  Board helpers
# ──────────────────────────────────────────

def create_board():
    """Return a fresh 3×3 board represented as a list of 9 cells."""
    return [" " for _ in range(9)]


def display_board(board):
    """Print the board with position hints on first display."""
    os.system("cls" if os.name == "nt" else "clear")
    print("\n  Tic-Tac-Toe\n")
    for row in range(3):
        cells = board[row * 3: row * 3 + 3]
        print("  " + " │ ".join(cells))
        if row < 2:
            print("  ──┼───┼──")
    print()


def display_board_with_indices():
    """Show position numbering (1-9) so the user knows how to enter moves."""
    print("\n  Position guide:\n")
    for row in range(3):
        nums = [str(row * 3 + col + 1) for col in range(3)]
        print("  " + " │ ".join(nums))
        if row < 2:
            print("  ──┼───┼──")
    print()


def check_winner(board, player):
    """Return True if *player* has won on *board*."""
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],   # columns
        [0, 4, 8], [2, 4, 6],               # diagonals
    ]
    return any(all(board[i] == player for i in line) for line in wins)


def is_board_full(board):
    return " " not in board


def get_available_moves(board):
    return [i for i, cell in enumerate(board) if cell == " "]


# ──────────────────────────────────────────
#  Minimax AI
# ──────────────────────────────────────────

def minimax(board, is_maximizing, ai_player, human_player):
    """
    Recursively evaluate every possible game state and return
    the best score for the current player.

    Scoring:
        +10  AI wins
        -10  Human wins
          0  Draw
    """
    if check_winner(board, ai_player):
        return 10
    if check_winner(board, human_player):
        return -10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best = -1000
        for move in get_available_moves(board):
            board[move] = ai_player
            score = minimax(board, False, ai_player, human_player)
            board[move] = " "
            best = max(best, score)
        return best
    else:
        best = 1000
        for move in get_available_moves(board):
            board[move] = human_player
            score = minimax(board, True, ai_player, human_player)
            board[move] = " "
            best = min(best, score)
        return best


def get_best_move(board, ai_player, human_player):
    """Return the index of the AI's optimal move."""
    best_score = -1000
    best_move = None
    for move in get_available_moves(board):
        board[move] = ai_player
        score = minimax(board, False, ai_player, human_player)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_move = move
    return best_move


# ──────────────────────────────────────────
#  Input helpers
# ──────────────────────────────────────────

def get_player_move(board, player_name, player_mark):
    """Prompt until a valid, unoccupied cell (1-9) is entered."""
    while True:
        try:
            raw = input(f"  {player_name} ({player_mark}) — enter position (1-9): ").strip()
            pos = int(raw) - 1
            if pos < 0 or pos > 8:
                print("  ⚠  Please enter a number between 1 and 9.\n")
                continue
            if board[pos] != " ":
                print("  ⚠  That cell is already taken. Choose another.\n")
                continue
            return pos
        except ValueError:
            print("  ⚠  Invalid input. Please enter a number between 1 and 9.\n")


def get_yes_no(prompt):
    """Return True for 'y', False for 'n'."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  ⚠  Please enter 'y' or 'n'.\n")


# ──────────────────────────────────────────
#  Game modes
# ──────────────────────────────────────────

def play_two_player(scores):
    """Run a full two-player round and update scores."""
    players = {
        "X": input("\n  Player 1 name (plays X): ").strip() or "Player 1",
        "O": input("  Player 2 name (plays O): ").strip() or "Player 2",
    }
    board = create_board()
    current_mark = "X"

    while True:
        display_board(board)
        name = players[current_mark]
        pos = get_player_move(board, name, current_mark)
        board[pos] = current_mark

        if check_winner(board, current_mark):
            display_board(board)
            print(f"  🎉  {name} wins!\n")
            scores[name] = scores.get(name, 0) + 1
            return

        if is_board_full(board):
            display_board(board)
            print("  🤝  It's a draw!\n")
            return

        current_mark = "O" if current_mark == "X" else "X"


def play_vs_ai(scores):
    """Run a full human-vs-AI round and update scores."""
    human_name = input("\n  Your name: ").strip() or "Player"

    mark_choice = ""
    while mark_choice not in ("x", "o"):
        mark_choice = input("  Play as X or O? ").strip().lower()

    human_mark = mark_choice.upper()
    ai_mark = "O" if human_mark == "X" else "X"
    ai_name = "AI"

    board = create_board()
    # X always goes first
    current_mark = "X"

    print("\n  Position guide — memorise this before we start!")
    display_board_with_indices()
    input("  Press Enter to begin…")

    while True:
        display_board(board)

        if current_mark == human_mark:
            pos = get_player_move(board, human_name, human_mark)
        else:
            print(f"  {ai_name} ({ai_mark}) is thinking…")
            pos = get_best_move(board, ai_mark, human_mark)

        board[pos] = current_mark

        if check_winner(board, current_mark):
            display_board(board)
            winner_name = human_name if current_mark == human_mark else ai_name
            if current_mark == human_mark:
                print(f"  🎉  {winner_name} wins! (Impressive — the AI slipped up!)\n")
            else:
                print(f"  🤖  {ai_name} wins! Better luck next time, {human_name}.\n")
            scores[winner_name] = scores.get(winner_name, 0) + 1
            return

        if is_board_full(board):
            display_board(board)
            print("  🤝  It's a draw! You matched the AI perfectly.\n")
            return

        current_mark = "O" if current_mark == "X" else "X"


# ──────────────────────────────────────────
#  Score display
# ──────────────────────────────────────────

def display_scores(scores):
    if not scores:
        print("\n  No scores yet.\n")
        return
    print("\n  ── Scoreboard ──────────────────")
    for name, wins in sorted(scores.items(), key=lambda x: -x[1]):
        print(f"  {name:<20} {wins} win{'s' if wins != 1 else ''}")
    print("  ────────────────────────────────\n")


# ──────────────────────────────────────────
#  Main menu
# ──────────────────────────────────────────

def main():
    scores = {}

    print("\n" + "=" * 42)
    print("   Tic-Tac-Toe with an Intelligent Adversary")
    print("=" * 42)

    while True:
        print("\n  MAIN MENU")
        print("  1. Two-player (local)")
        print("  2. Single-player vs AI")
        print("  3. View scoreboard")
        print("  4. Quit")

        choice = input("\n  Select an option (1-4): ").strip()

        if choice == "1":
            play_two_player(scores)
            if not get_yes_no("  Play again? (y/n): "):
                continue
            play_two_player(scores)

        elif choice == "2":
            play_vs_ai(scores)
            if get_yes_no("  Play again? (y/n): "):
                play_vs_ai(scores)

        elif choice == "3":
            display_scores(scores)

        elif choice == "4":
            print("\n  Thanks for playing. Goodbye!\n")
            sys.exit(0)

        else:
            print("  ⚠  Invalid choice. Enter 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()
