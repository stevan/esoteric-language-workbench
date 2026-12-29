import sys

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def play(moves):
    board, winner = ['.'] * 9, None
    for i, move in enumerate(moves):
        if winner or '.' not in board:
            return board, f'move {i + 1}: the game is over'
        if not 1 <= move <= 9:
            return board, f'move {i + 1}: {move} is not a square'
        if board[move - 1] != '.':
            return board, f'move {i + 1}: {move} is taken'
        who = 'XO'[i % 2]
        board[move - 1] = who
        if any(all(board[s] == who for s in line) for line in LINES):
            winner = who
    return board, f'{winner} wins' if winner else 'not finished' if '.' in board else 'a draw'


for line in sys.stdin:
    board, result = play([int(m) for m in line.split()])
    for row in range(0, 9, 3):
        print(''.join(board[row:row + 3]))
    print(result + '\n')
