# tictactoe-xs

A minimal TypeScript implementation of tic-tac-toe.

```typescript
import { TicTacToe } from 'tictactoe-xs';

const game = new TicTacToe();

// Make moves (0-8 for board positions)
game.makeMoveForX(0); // X plays at position 0
game.makeMoveForO(4); // O plays at position 4
game.makeMoveForX(1); // X plays at position 1

// Throws error if player tries to move out of turn
try {
  game.makeMoveForX(2); // Error! It's O's turn
} catch (e) {
  console.error(e.message); // "It's not X's turn"
}

// Get game state
const state = game.getState();
console.log(state.status); // 'playing', 'win', or 'draw'
console.log(state.winner); // 'X', 'O', or null

// Reset game
game.reset();
```

## Board Position Layout

```
0 | 1 | 2
---------
3 | 4 | 5
---------
6 | 7 | 8
```
