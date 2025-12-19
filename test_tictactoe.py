"""Tests for the TicTacToe game library."""

import pytest
from tictactoe import TicTacToe


class TestTicTacToe:
    """Test suite for TicTacToe game."""

    def test_x_wins_with_horizontal_line(self):
        """Test that X can win with a horizontal line."""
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
