"""TicTacToe game implementation in Python."""

from typing import Literal, Optional, Tuple
from pydantic import BaseModel, ConfigDict, Field

# Type definitions
Player = Literal['X', 'O']
Cell = Optional[Player]
Board = Tuple[Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell]
GameStatus = Literal['playing', 'win', 'draw']


class GameState(BaseModel):
    """Represents the complete state of a TicTacToe game."""

    model_config = ConfigDict(use_enum_values=True)

    board: Board = Field(
        ..., description="The current board state with 9 cells"
    )
    current_player: Player = Field(
        ..., description="The player whose turn it is"
    )
    status: GameStatus = Field(
        ..., description="The current game status"
    )
    winner: Optional[Player] = Field(
        None, description="The winning player if game is won"
    )


class TicTacToe:
    """A minimal TicTacToe game implementation."""

    def __init__(self) -> None:
        """Initialize a new TicTacToe game."""
        self._board: Board = (None, None, None, None, None, None, None, None, None)
        self._current_player: Player = 'X'
        self._status: GameStatus = 'playing'
        self._winner: Optional[Player] = None

    def get_state(self) -> GameState:
        """Get the current game state.

        Returns:
            GameState: The current state of the game including board, current player,
                status, and winner.
        """
        return GameState(
            board=self._board,
            current_player=self._current_player,
            status=self._status,
            winner=self._winner
        )

    def make_move_for_x(self, position: int) -> None:
        """Make a move for player X.

        Args:
            position: The board position (0-8) where X wants to move.

        Raises:
            ValueError: If it's not X's turn, position is invalid, game is over,
                or position is already occupied.
        """
        self._make_move_for_player('X', position)

    def make_move_for_o(self, position: int) -> None:
        """Make a move for player O.

        Args:
            position: The board position (0-8) where O wants to move.

        Raises:
            ValueError: If it's not O's turn, position is invalid, game is over,
                or position is already occupied.
        """
        self._make_move_for_player('O', position)

    def reset(self) -> None:
        """Reset the game to its initial state."""
        self._board = (None, None, None, None, None, None, None, None, None)
        self._current_player = 'X'
        self._status = 'playing'
        self._winner = None

    def _make_move_for_player(self, player: Player, position: int) -> None:
        """Internal method to process a move for a specific player.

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

        # Convert tuple to list for modification
        board_list = list(self._board)
        board_list[position] = player
        self._board = tuple(board_list)

        # Check game status after the move
        self._check_game_status()

        # Switch player if game is still playing
        if self._status == 'playing':
            self._current_player = 'O' if self._current_player == 'X' else 'X'

    def _check_game_status(self) -> None:
        """Check the game status after a move.

        Updates the status and winner if the game has ended.
        """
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

        # Check for draw
        if all(cell is not None for cell in self._board):
            self._status = 'draw'
