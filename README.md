# tictactoe-xs

A minimal Python 3.12 implementation of tic-tac-toe.

## Installation

```bash
pip install pydantic pytest
```

## Usage

```python
from tictactoe import TicTacToe

game = TicTacToe()

# Make moves (0-8 for board positions)
game.make_move_for_x(0)  # X plays at position 0
game.make_move_for_o(4)  # O plays at position 4
game.make_move_for_x(1)  # X plays at position 1

# Throws error if player tries to move out of turn
try:
    game.make_move_for_x(2)  # Error! It's O's turn
except ValueError as e:
    print(e)  # "It's not X's turn"

# Get game state
state = game.get_state()
print(state.status)  # 'playing', 'win', or 'draw'
print(state.winner)  # 'X', 'O', or None

# Reset game
game.reset()
```

## Board Position Layout

```
0 | 1 | 2
---------
3 | 4 | 5
---------
6 | 7 | 8
```

## Running Tests

```bash
pytest test_tictactoe.py
```
