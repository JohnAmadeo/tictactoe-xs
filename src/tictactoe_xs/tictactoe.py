"""TicTacToe game engine implementation."""

from typing import Literal, Optional, Tuple
from pydantic import BaseModel, field_validator

# Type definitions
Player = Literal['X', 'O']
Cell = Optional[Player]
Board = Tuple[Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell]
GameStatus = Literal['playing', 'win', 'draw']


class GameState(BaseModel):
    """Represents the state of a tic-tac-toe game."""
    board: Tuple[Cell, ...] = ()
    current_player: Player
    status: GameStatus
    winner: Optional[Player] = None

    @field_validator('current_player')
    @classmethod
    def validate_player(cls, v: str) -> str:
        """Validate that current_player is 'X' or 'O'."""
        if v not in ('X', 'O'):
            raise ValueError("current_player must be 'X' or 'O'")
        return v

    @field_validator('status')
    @classmethod
    def validate_status(cls, v: str) -> str:
        """Validate that status is one of the allowed values."""
        if v not in ('playing', 'win', 'draw'):
            raise ValueError("status must be 'playing', 'win', or 'draw'")
        return v


class TicTacToe:
    """A minimal tic-tac-toe game engine.

    Manages game state, validates moves, detects win/draw conditions,
    and enforces turn alternation.
    """

    def __init__(self) -> None:
        """Initialize a new tic-tac-toe game."""
        self._board: list[Cell] = [None] * 9
        self._current_player: Player = 'X'
        self._status: GameStatus = 'playing'
        self._winner: Optional[Player] = None

    def get_state(self) -> GameState:
        """Get the current game state.

        Returns:
            GameState: An immutable snapshot of the current game state.
        """
        return GameState(
            board=tuple(self._board),
            current_player=self._current_player,
            status=self._status,
            winner=self._winner
        )

    def make_move_for_x(self, position: int) -> None:
        """Make a move for player X.

        Args:
            position: Board position (0-8).

        Raises:
            ValueError: If the position is invalid or already occupied.
            RuntimeError: If it's not X's turn or the game is already over.
        """
        self._make_move_for_player('X', position)

    def make_move_for_o(self, position: int) -> None:
        """Make a move for player O.

        Args:
            position: Board position (0-8).

        Raises:
            ValueError: If the position is invalid or already occupied.
            RuntimeError: If it's not O's turn or the game is already over.
        """
        self._make_move_for_player('O', position)

    def _make_move_for_player(self, player: Player, position: int) -> None:
        """Internal method to make a move for the given player.

        Args:
            player: The player making the move ('X' or 'O').
            position: Board position (0-8).

        Raises:
            ValueError: If the position is invalid or already occupied.
            RuntimeError: If it's not the player's turn or the game is already over.
        """
        if self._current_player != player:
            raise RuntimeError(f"It's not {player}'s turn")

        if position < 0 or position > 8:
            raise ValueError(
                f"Invalid position: {position}. Must be between 0 and 8"
            )

        if self._status != 'playing':
            raise RuntimeError(
                f"Game is already over with status: {self._status}"
            )

        if self._board[position] is not None:
            raise ValueError(f"Position {position} is already occupied")

        self._board[position] = player
        self._check_game_status()

        if self._status == 'playing':
            self._current_player = 'O' if self._current_player == 'X' else 'X'

    def _check_game_status(self) -> None:
        """Check if the game has reached a win or draw state."""
        win_patterns = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]

        for pattern in win_patterns:
            a, b, c = pattern
            if (self._board[a] is not None and
                self._board[a] == self._board[b] and
                self._board[a] == self._board[c]):
                self._status = 'win'
                self._winner = self._board[a]
                return

        if all(cell is not None for cell in self._board):
            self._status = 'draw'

    def reset(self) -> None:
        """Reset the game to its initial state."""
        self._board = [None] * 9
        self._current_player = 'X'
        self._status = 'playing'
        self._winner = None
