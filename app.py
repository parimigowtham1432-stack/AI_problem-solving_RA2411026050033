from flask import Flask, render_template, request, jsonify
from game_logic import get_best_move

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/move', methods=['POST'])
def move():
    data = request.json
    board = data.get('board')
    ai_symbol = data.get('ai_symbol', 'O')
    minimax_res = get_best_move(board[:], ai_symbol, method='minimax')
    alpha_beta_res = get_best_move(board[:], ai_symbol, method='alpha_beta')
    return jsonify({
        'position': alpha_beta_res['position'],
        'metrics': {
            'minimax': {'nodes': minimax_res['nodes'], 'time': round(minimax_res['time'], 4)},
            'alpha_beta': {'nodes': alpha_beta_res['nodes'], 'time': round(alpha_beta_res['time'], 4)}
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
