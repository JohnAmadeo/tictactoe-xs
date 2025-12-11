"""Test suite for the TicTacToe game engine."""

import pytest
from tictactoe import TicTacToe


class TestTicTacToe:
    """Tests for TicTacToe game logic."""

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

    def test_initial_state(self) -> None:
        """Test that the game starts with correct initial state."""
        game = TicTacToe()
        state = game.get_state()

        assert state.status == 'playing'
        assert state.current_player == 'X'
        assert state.winner is None
        assert all(cell is None for cell in state.board)

    def test_turn_validation(self) -> None:
        """Test that players cannot move out of turn."""
        game = TicTacToe()
        game.make_move_for_x(0)

        with pytest.raises(ValueError, match="It's not X's turn"):
            game.make_move_for_x(1)

    def test_position_validation(self) -> None:
        """Test that positions must be between 0 and 8."""
        game = TicTacToe()

        with pytest.raises(ValueError, match="Invalid position: -1"):
            game.make_move_for_x(-1)

        with pytest.raises(ValueError, match="Invalid position: 9"):
            game.make_move_for_x(9)

    def test_cell_occupancy_validation(self) -> None:
        """Test that occupied cells cannot be overwritten."""
        game = TicTacToe()
        game.make_move_for_x(0)
        game.make_move_for_o(1)

        with pytest.raises(ValueError, match="Position 0 is already occupied"):
            game.make_move_for_x(0)

    def test_game_state_validation(self) -> None:
        """Test that moves cannot be made after game ends."""
        game = TicTacToe()

        # X wins
        game.make_move_for_x(0)
        game.make_move_for_o(3)
        game.make_move_for_x(1)
        game.make_move_for_o(4)
        game.make_move_for_x(2)

        # Game is over, so even though it's still X's turn, we can't move
        with pytest.raises(ValueError, match="Game is already over"):
            game.make_move_for_x(5)

    def test_draw_detection(self) -> None:
        """Test that a full board with no winner is detected as a draw."""
        game = TicTacToe()

        # Play to a draw - carefully arranged to avoid any winning patterns
        # X: 0, 2, 5, 6, 7
        # O: 1, 3, 4, 8
        game.make_move_for_x(0)  # X at 0
        game.make_move_for_o(1)  # O at 1
        game.make_move_for_x(2)  # X at 2
        game.make_move_for_o(3)  # O at 3
        game.make_move_for_x(5)  # X at 5
        game.make_move_for_o(4)  # O at 4
        game.make_move_for_x(6)  # X at 6
        game.make_move_for_o(8)  # O at 8
        game.make_move_for_x(7)  # X at 7

        state = game.get_state()
        assert state.status == 'draw'
        assert state.winner is None

    def test_vertical_win(self) -> None:
        """Test that vertical wins are detected correctly."""
        game = TicTacToe()

        # X wins left column
        game.make_move_for_x(0)
        game.make_move_for_o(1)
        game.make_move_for_x(3)
        game.make_move_for_o(2)
        game.make_move_for_x(6)

        state = game.get_state()
        assert state.status == 'win'
        assert state.winner == 'X'

    def test_diagonal_win(self) -> None:
        """Test that diagonal wins are detected correctly."""
        game = TicTacToe()

        # X wins diagonal (0, 4, 8)
        game.make_move_for_x(0)
        game.make_move_for_o(1)
        game.make_move_for_x(4)
        game.make_move_for_o(2)
        game.make_move_for_x(8)

        state = game.get_state()
        assert state.status == 'win'
        assert state.winner == 'X'

    def test_reset(self) -> None:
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

    def test_board_state_immutability(self) -> None:
        """Test that returned board state is immutable (tuple)."""
        game = TicTacToe()
        game.make_move_for_x(0)
        state = game.get_state()

        # Verify it's a tuple
        assert isinstance(state.board, tuple)
        assert state.board[0] == 'X'
