"""TicTacToe game library - A minimal Python implementation of tic-tac-toe."""

from typing import Literal, Optional, Tuple
from pydantic import BaseModel, ConfigDict, Field


# Type definitions
Player = Literal['X', 'O']
Cell = Optional[Player]
Board = Tuple[Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell]
GameStatus = Literal['playing', 'win', 'draw']


class GameState(BaseModel):
    """Immutable game state representation."""
    model_config = ConfigDict(frozen=True)

    board: Board
    current_player: Player
    status: GameStatus
    winner: Optional[Player] = None


class TicTacToe:
    """TicTacToe game engine with move validation and win detection."""

    def __init__(self) -> None:
        """Initialize a new game with empty board and X to play."""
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
            board=tuple(self._board),  # type: ignore
            current_player=self._current_player,
            status=self._status,
            winner=self._winner
        )

    def make_move_for_x(self, position: int) -> None:
        """Make a move for player X.

        Args:
            position: Board position (0-8) where X wants to play.

        Raises:
            ValueError: If move is invalid (out of turn, invalid position, occupied, or game over).
        """
        self._make_move_for_player('X', position)

    def make_move_for_o(self, position: int) -> None:
        """Make a move for player O.

        Args:
            position: Board position (0-8) where O wants to play.

        Raises:
            ValueError: If move is invalid (out of turn, invalid position, occupied, or game over).
        """
        self._make_move_for_player('O', position)

    def _make_move_for_player(self, player: Player, position: int) -> None:
        """Internal method to make a move for the given player.

        Args:
            player: The player making the move ('X' or 'O').
            position: The board position (0-8).

        Raises:
            ValueError: If the move is invalid for any reason.
        """
        if self._current_player != player:
            raise ValueError(f"It's not {player}'s turn")

        if position < 0 or position > 8:
            raise ValueError(f"Invalid position: {position}. Must be between 0 and 8")

        if self._status != 'playing':
            raise ValueError(f"Game is already over with status: {self._status}")

        if self._board[position] is not None:
            raise ValueError(f"Position {position} is already occupied")

        self._board[position] = player
        self._check_game_status()

        if self._status == 'playing':
            self._current_player = 'O' if self._current_player == 'X' else 'X'

    def _check_game_status(self) -> None:
        """Check if the game has ended (win or draw) and update game status."""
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
        """Reset the game to initial state."""
        self._board = [None] * 9
        self._current_player = 'X'
        self._status = 'playing'
        self._winner = None


__all__ = [
    'TicTacToe',
    'GameState',
    'Player',
    'Cell',
    'Board',
    'GameStatus',
]
