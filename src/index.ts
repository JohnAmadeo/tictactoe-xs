export type Player = 'X' | 'O';
export type Cell = Player | null;
export type Board = [Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell, Cell];
export type GameStatus = 'playing' | 'win' | 'draw';

export interface GameState {
  board: Board;
  currentPlayer: Player;
  status: GameStatus;
  winner: Player | null;
}

export class TicTacToe {
  private board: Board;
  private currentPlayer: Player;
  private status: GameStatus;
  private winner: Player | null;

  constructor() {
    this.board = [null, null, null, null, null, null, null, null, null];
    this.currentPlayer = 'X';
    this.status = 'playing';
    this.winner = null;
  }

  getState(): GameState {
    return {
      board: [...this.board] as Board,
      currentPlayer: this.currentPlayer,
      status: this.status,
      winner: this.winner
    };
  }

  makeMoveForX(position: number): void {
    this.makeMoveForPlayer('X', position);
  }

  makeMoveForO(position: number): void {
    this.makeMoveForPlayer('O', position);
  }

  private makeMoveForPlayer(player: Player, position: number): void {
    if (this.currentPlayer !== player) {
      throw new Error(`It's not ${player}'s turn`);
    }

    if (position < 0 || position > 8) {
      throw new Error(`Invalid position: ${position}. Must be between 0 and 8`);
    }

    if (this.status !== 'playing') {
      throw new Error(`Game is already over with status: ${this.status}`);
    }

    if (this.board[position] !== null) {
      throw new Error(`Position ${position} is already occupied`);
    }

    this.board[position] = player;
    this.checkGameStatus();

    if (this.status === 'playing') {
      this.currentPlayer = this.currentPlayer === 'X' ? 'O' : 'X';
    }
  }

  private checkGameStatus(): void {
    const winPatterns = [
      [0, 1, 2], [3, 4, 5], [6, 7, 8], // rows
      [0, 3, 6], [1, 4, 7], [2, 5, 8], // columns
      [0, 4, 8], [2, 4, 6]             // diagonals
    ];

    for (const pattern of winPatterns) {
      const [a, b, c] = pattern;
      if (
        this.board[a] !== null &&
        this.board[a] === this.board[b] &&
        this.board[a] === this.board[c]
      ) {
        this.status = 'win';
        this.winner = this.board[a];
        return;
      }
    }

    if (this.board.every(cell => cell !== null)) {
      this.status = 'draw';
    }
  }

  reset(): void {
    this.board = [null, null, null, null, null, null, null, null, null];
    this.currentPlayer = 'X';
    this.status = 'playing';
    this.winner = null;
  }
}
