import { TicTacToe } from './index';

describe('TicTacToe', () => {
  it('should allow X to win with a horizontal line', () => {
    const game = new TicTacToe();

    // X wins top row
    game.makeMoveForX(0);
    game.makeMoveForO(3);
    game.makeMoveForX(1);
    game.makeMoveForO(4);
    game.makeMoveForX(2); // X wins

    const state = game.getState();
    expect(state.status).toBe('win');
    expect(state.winner).toBe('X');
  });
});
