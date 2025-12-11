"""Test suite for TicTacToe game engine."""

import pytest
from tictactoe_xs import TicTacToe


def test_should_allow_x_to_win_with_a_horizontal_line():
    """Test that X can win with a horizontal line on the top row."""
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


def test_game_initialization():
    """Test that a new game is initialized correctly."""
    game = TicTacToe()
    state = game.get_state()

    assert state.status == 'playing'
    assert state.current_player == 'X'
    assert state.winner is None
    assert all(cell is None for cell in state.board)


def test_turn_validation():
    """Test that players must alternate turns."""
    game = TicTacToe()

    game.make_move_for_x(0)

    with pytest.raises(ValueError, match="It's not X's turn"):
        game.make_move_for_x(1)


def test_position_validation():
    """Test that invalid positions are rejected."""
    game = TicTacToe()

    with pytest.raises(ValueError, match="Invalid position"):
        game.make_move_for_x(-1)

    with pytest.raises(ValueError, match="Invalid position"):
        game.make_move_for_x(9)


def test_occupied_cell_validation():
    """Test that occupied cells cannot be overwritten."""
    game = TicTacToe()

    game.make_move_for_x(0)

    with pytest.raises(ValueError, match="Position 0 is already occupied"):
        game.make_move_for_o(0)


def test_game_state_validation():
    """Test that moves cannot be made after game ends."""
    game = TicTacToe()

    # X wins
    game.make_move_for_x(0)
    game.make_move_for_o(3)
    game.make_move_for_x(1)
    game.make_move_for_o(4)
    game.make_move_for_x(2)  # X wins

    with pytest.raises(ValueError, match="Game is already over"):
        game.make_move_for_x(5)  # X tries to move when game is over


def test_vertical_win():
    """Test that vertical wins are detected."""
    game = TicTacToe()

    game.make_move_for_x(0)
    game.make_move_for_o(1)
    game.make_move_for_x(3)
    game.make_move_for_o(4)
    game.make_move_for_x(6)  # X wins left column

    state = game.get_state()
    assert state.status == 'win'
    assert state.winner == 'X'


def test_diagonal_win():
    """Test that diagonal wins are detected."""
    game = TicTacToe()

    game.make_move_for_x(0)
    game.make_move_for_o(1)
    game.make_move_for_x(4)
    game.make_move_for_o(2)
    game.make_move_for_x(8)  # X wins diagonal

    state = game.get_state()
    assert state.status == 'win'
    assert state.winner == 'X'


def test_draw_condition():
    """Test that draws are detected when board is full with no winner."""
    game = TicTacToe()

    # Play moves that fill the board without a winner
    # Board layout: 0 1 2 / 3 4 5 / 6 7 8
    # Final: X O X / X O O / O X X (no three in a row)
    game.make_move_for_x(0)  # X at 0
    game.make_move_for_o(1)  # O at 1
    game.make_move_for_x(2)  # X at 2
    game.make_move_for_o(4)  # O at 4
    game.make_move_for_x(3)  # X at 3
    game.make_move_for_o(5)  # O at 5
    game.make_move_for_x(7)  # X at 7
    game.make_move_for_o(6)  # O at 6
    game.make_move_for_x(8)  # X at 8 - board full, no winner

    state = game.get_state()
    assert state.status == 'draw'
    assert state.winner is None


def test_reset():
    """Test that reset restores the game to initial state."""
    game = TicTacToe()

    game.make_move_for_x(0)
    game.make_move_for_o(1)

    game.reset()

    state = game.get_state()
    assert state.status == 'playing'
    assert state.current_player == 'X'
    assert state.winner is None
    assert all(cell is None for cell in state.board)
