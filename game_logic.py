import time
import copy

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)] # 3x3 board
        self.current_winner = None

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def empty_squares(self):
        return ' ' in self.board

    def num_empty_squares(self):
        return self.board.count(' ')

    def make_move(self, square, letter):
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        row_ind = square // 3
        row = self.board[row_ind*3 : (row_ind + 1)*3]
        if all([spot == letter for spot in row]): return True
        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([spot == letter for spot in column]): return True
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]): return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]): return True
        return False

def minimax(state, player, max_player):
    global nodes_count
    nodes_count += 1
    if state.current_winner == max_player: return {'position': None, 'score': 1 * (state.num_empty_squares() + 1)}
    elif state.current_winner != ' ' and state.current_winner is not None: return {'position': None, 'score': -1 * (state.num_empty_squares() + 1)}
    elif not state.empty_squares(): return {'position': None, 'score': 0}
    if player == max_player: best = {'position': None, 'score': -float('inf')}
    else: best = {'position': None, 'score': float('inf')}
    for possible_move in state.available_moves():
        state.make_move(possible_move, player)
        sim_score = minimax(state, 'O' if player == 'X' else 'X', max_player)
        state.board[possible_move] = ' '
        state.current_winner = None
        sim_score['position'] = possible_move
        if player == max_player:
            if sim_score['score'] > best['score']: best = sim_score
        else:
            if sim_score['score'] < best['score']: best = sim_score
    return best

def alpha_beta(state, player, max_player, alpha, beta):
    global nodes_count
    nodes_count += 1
    if state.current_winner == max_player: return {'position': None, 'score': 1 * (state.num_empty_squares() + 1)}
    elif state.current_winner != ' ' and state.current_winner is not None: return {'position': None, 'score': -1 * (state.num_empty_squares() + 1)}
    elif not state.empty_squares(): return {'position': None, 'score': 0}
    if player == max_player: best = {'position': None, 'score': -float('inf')}
    else: best = {'position': None, 'score': float('inf')}
    for possible_move in state.available_moves():
        state.make_move(possible_move, player)
        sim_score = alpha_beta(state, 'O' if player == 'X' else 'X', max_player, alpha, beta)
        state.board[possible_move] = ' '
        state.current_winner = None
        sim_score['position'] = possible_move
        if player == max_player:
            if sim_score['score'] > best['score']: best = sim_score
            alpha = max(alpha, best['score'])
        else:
            if sim_score['score'] < best['score']: best = sim_score
            beta = min(beta, best['score'])
        if beta <= alpha: break
    return best

nodes_count = 0
def get_best_move(board_state, ai_symbol='O', method='alpha_beta'):
    global nodes_count
    nodes_count = 0
    game = TicTacToe()
    game.board = board_state
    for i in range(9):
        if game.board[i] != ' ':
            if game.winner(i, game.board[i]):
                game.current_winner = game.board[i]
                break
    start_time = time.time()
    if method == 'minimax': result = minimax(game, ai_symbol, ai_symbol)
    else: result = alpha_beta(game, ai_symbol, ai_symbol, -float('inf'), float('inf'))
    return {'position': result['position'], 'nodes': nodes_count, 'time': (time.time() - start_time) * 1000}
