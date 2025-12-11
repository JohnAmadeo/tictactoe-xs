"""Test suite for the TicTacToe game engine."""

import pytest
from tictactoe_xs import TicTacToe


def test_should_allow_x_to_win_with_a_horizontal_line():
    """Test that X can win with a horizontal line (top row)."""
    game = TicTacToe()

    # X wins top row
    game.make_move_for_x(0)
    game.make_move_for_o(3)
    game.make_move_for_x(1)
    game.make_move_for_o(4)
    game.make_move_for_x(2)  # X wins

    state = game.get_state()
    assert state.status == 'win'
    assert state.winner == 'X'


def test_turn_validation_prevents_out_of_turn_moves():
    """Test that a player cannot move out of turn."""
    game = TicTacToe()
    game.make_move_for_x(0)

    with pytest.raises(RuntimeError, match="It's not X's turn"):
        game.make_move_for_x(1)


def test_position_validation_rejects_invalid_positions():
    """Test that invalid positions are rejected."""
    game = TicTacToe()

    with pytest.raises(ValueError, match="Invalid position"):
        game.make_move_for_x(-1)

    with pytest.raises(ValueError, match="Invalid position"):
        game.make_move_for_x(9)


def test_cell_occupancy_validation_prevents_overwriting():
    """Test that occupied cells cannot be overwritten."""
    game = TicTacToe()
    game.make_move_for_x(0)

    with pytest.raises(ValueError, match="Position 0 is already occupied"):
        game.make_move_for_o(0)


def test_game_state_validation_prevents_moves_after_game_ends():
    """Test that moves are prevented after the game ends."""
    game = TicTacToe()

    # Play a winning game
    game.make_move_for_x(0)
    game.make_move_for_o(3)
    game.make_move_for_x(1)
    game.make_move_for_o(4)
    game.make_move_for_x(2)  # X wins

    # Attempt to move after game ends (it would be X's turn next)
    with pytest.raises(RuntimeError, match="Game is already over"):
        game.make_move_for_x(5)


def test_vertical_win_detection():
    """Test that vertical wins are detected."""
    game = TicTacToe()

    # X wins left column
    game.make_move_for_x(0)
    game.make_move_for_o(1)
    game.make_move_for_x(3)
    game.make_move_for_o(2)
    game.make_move_for_x(6)  # X wins

    state = game.get_state()
    assert state.status == 'win'
    assert state.winner == 'X'


def test_diagonal_win_detection():
    """Test that diagonal wins are detected."""
    game = TicTacToe()

    # X wins main diagonal
    game.make_move_for_x(0)
    game.make_move_for_o(1)
    game.make_move_for_x(4)
    game.make_move_for_o(2)
    game.make_move_for_x(8)  # X wins

    state = game.get_state()
    assert state.status == 'win'
    assert state.winner == 'X'


def test_draw_detection():
    """Test that draws are correctly detected."""
    game = TicTacToe()

    # Play to a draw
    game.make_move_for_x(0)  # X: 0
    game.make_move_for_o(1)  # O: 1
    game.make_move_for_x(2)  # X: 2
    game.make_move_for_o(3)  # O: 3
    game.make_move_for_x(4)  # X: 4
    game.make_move_for_o(6)  # O: 6
    game.make_move_for_x(5)  # X: 5
    game.make_move_for_o(8)  # O: 8
    game.make_move_for_x(7)  # X: 7 - board full, no winner

    state = game.get_state()
    assert state.status == 'draw'
    assert state.winner is None


def test_game_reset():
    """Test that the game can be reset to initial state."""
    game = TicTacToe()

    # Play a few moves
    game.make_move_for_x(0)
    game.make_move_for_o(4)
    game.make_move_for_x(1)

    # Reset the game
    game.reset()

    state = game.get_state()
    assert state.status == 'playing'
    assert state.current_player == 'X'
    assert state.winner is None
    assert all(cell is None for cell in state.board)


def test_get_state_returns_immutable_board():
    """Test that get_state returns an immutable board state."""
    game = TicTacToe()
    game.make_move_for_x(0)

    state = game.get_state()
    assert isinstance(state.board, tuple)
    assert state.board[0] == 'X'
