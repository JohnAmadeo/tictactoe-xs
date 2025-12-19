"""Tests for the TicTacToe game."""

import pytest
from src.tictactoe import TicTacToe


class TestTicTacToe:
    """Test suite for the TicTacToe game."""

    def test_should_allow_x_to_win_with_a_horizontal_line(self) -> None:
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
