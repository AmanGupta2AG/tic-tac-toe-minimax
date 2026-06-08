# Tic-Tac-Toe with an Intelligent Adversary

A Python-based Tic-Tac-Toe game with both a **local two-player mode** and an **unbeatable single-player mode** powered by the **Minimax algorithm**.

---

## Overview

This project started as a way to transition from passive tech enthusiast to active creator. What began as a simple game quickly became an exploration of recursive algorithms, game theory, and clean software design.

The highlight is the AI opponent — it uses the **Minimax algorithm**, a foundational decision-making technique in game theory, to evaluate every possible future board state and always play the optimal move. You cannot beat it. The best you can do is draw.

---

## Features

| Feature | Details |
|---|---|
| 🎮 Two-player mode | Play locally against a friend on the same machine |
| 🤖 AI opponent | Unbeatable AI powered by the Minimax algorithm |
| 📊 Score tracking | Wins are tracked across multiple rounds in one session |
| 🛡️ Input validation | Handles all invalid inputs gracefully — no crashes |
| 🖥️ Clean CLI | Simple, readable command-line interface |

---

## Getting Started

### Prerequisites

- Python 3.7 or higher
- No external libraries required — the standard library is all you need

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR-USERNAME/tic-tac-toe-minimax.git
   cd tic-tac-toe-minimax
   ```

2. **Run the game**
   ```bash
   python tictactoe.py
   ```

That's it. No `pip install`, no virtual environments, no setup files.

---

## How to Play

When you launch the game, you'll see this menu:

```
==========================================
   Tic-Tac-Toe with an Intelligent Adversary
==========================================

  MAIN MENU
  1. Two-player (local)
  2. Single-player vs AI
  3. View scoreboard
  4. Quit
```

### Two-Player Mode
Both players enter their names. Player 1 is **X** and goes first. Players alternate entering a position number (1–9) based on the guide below:

```
  1 │ 2 │ 3
  ──┼───┼──
  4 │ 5 │ 6
  ──┼───┼──
  7 │ 8 │ 9
```

### Single-Player vs AI
- Choose your mark (X or O)
- X always goes first
- The AI calculates its move using Minimax — it will never make a mistake

---

## How the AI Works: The Minimax Algorithm

The Minimax algorithm is a recursive decision-making strategy used in two-player zero-sum games. It works by simulating every possible sequence of moves from the current board state and assigning a score to each outcome:

| Outcome | Score |
|---|---|
| AI wins | `+10` |
| Human wins | `-10` |
| Draw | `0` |

The AI (the **maximizing** player) always tries to pick the move with the **highest** score. The human (the **minimizing** player) is assumed to also play optimally, always choosing the move that leads to the **lowest** score from the AI's perspective.

### Decision Tree (simplified)

```
Current Board
     │
     ├─── Move A ─── AI evaluates all responses ─── score: +10
     ├─── Move B ─── AI evaluates all responses ─── score:   0
     └─── Move C ─── AI evaluates all responses ─── score:  -10

AI picks Move A.
```

Because Tic-Tac-Toe has a finite, manageable number of game states (at most 9! = 362,880), Minimax can explore the **entire decision tree** without pruning, guaranteeing the optimal move every time.

### Key function

```python
def minimax(board, is_maximizing, ai_player, human_player):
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
```

---

## Project Structure

```
tic-tac-toe-minimax/
│
├── tictactoe.py     # Main game file — all logic lives here
└── README.md        # This file
```

---

## What I Learned

This project was built over three to four weeks:

- **Weeks 1–2**: Learning Python fundamentals — syntax, data structures (lists, dictionaries), control flow (loops, conditionals), and functions.
- **Weeks 3–4**: Designing the game logic, handling edge cases, and deeply understanding how recursion works through implementing Minimax.

The biggest challenge was wrapping my head around recursive thinking — the idea that a function calls itself with a modified state until it hits a base case. Tracing through the Minimax call stack on paper was the turning point.

---

## License

This project is open source and available under the [MIT License](LICENSE).

---

## Author

Built with curiosity and determination as a first step from tech enthusiast to creator.
