from typing import Literal, Optional, Tuple
from pydantic import BaseModel, field_validator


Player = Literal['X', 'O']
Cell = Optional[Player]
Board = Tuple[Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell]
GameStatus = Literal['playing', 'win', 'draw']


class GameState(BaseModel):
    board: Board
    current_player: Player
    status: GameStatus
    winner: Optional[Player] = None

    @field_validator('board')
    @classmethod
    def validate_board(cls, v: Board) -> Board:
        if len(v) != 9:
            raise ValueError('Board must have exactly 9 cells')
        return v

    @field_validator('current_player')
    @classmethod
    def validate_current_player(cls, v: Player) -> Player:
        if v not in ('X', 'O'):
            raise ValueError("Current player must be 'X' or 'O'")
        return v

    @field_validator('status')
    @classmethod
    def validate_status(cls, v: GameStatus) -> GameStatus:
        if v not in ('playing', 'win', 'draw'):
            raise ValueError("Status must be 'playing', 'win', or 'draw'")
        return v

    @field_validator('winner')
    @classmethod
    def validate_winner(cls, v: Optional[Player]) -> Optional[Player]:
        if v is not None and v not in ('X', 'O'):
            raise ValueError("Winner must be 'X', 'O', or None")
        return v


class TicTacToe:
    def __init__(self) -> None:
        self._board: list[Cell] = [None] * 9
        self._current_player: Player = 'X'
        self._status: GameStatus = 'playing'
        self._winner: Optional[Player] = None

    def get_state(self) -> GameState:
        board_tuple: Board = tuple(self._board)  # type: ignore
        return GameState(
            board=board_tuple,
            current_player=self._current_player,
            status=self._status,
            winner=self._winner
        )

    def make_move_for_x(self, position: int) -> None:
        self._make_move_for_player('X', position)

    def make_move_for_o(self, position: int) -> None:
        self._make_move_for_player('O', position)

    def _make_move_for_player(self, player: Player, position: int) -> None:
        if self._current_player != player:
            raise ValueError(f"It's not {player}'s turn")

        if position < 0 or position > 8:
            raise ValueError(f'Invalid position: {position}. Must be between 0 and 8')

        if self._status != 'playing':
            raise ValueError(f'Game is already over with status: {self._status}')

        if self._board[position] is not None:
            raise ValueError(f'Position {position} is already occupied')

        self._board[position] = player
        self._check_game_status()

        if self._status == 'playing':
            self._current_player = 'O' if self._current_player == 'X' else 'X'

    def _check_game_status(self) -> None:
        win_patterns = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]

        for pattern in win_patterns:
            a, b, c = pattern
            if (
                self._board[a] is not None
                and self._board[a] == self._board[b]
                and self._board[a] == self._board[c]
            ):
                self._status = 'win'
                self._winner = self._board[a]
                return

        if all(cell is not None for cell in self._board):
            self._status = 'draw'

    def reset(self) -> None:
        self._board = [None] * 9
        self._current_player = 'X'
        self._status = 'playing'
        self._winner = None
