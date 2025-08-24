# by Bhavay Arora
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'replace_this_with_a_random_secret_key'

@app.route('/')
def index():
    board = session.get('board', [''] * 9)
    winner = session.get('winner', None)
    return render_template('index.html', board=board, winner=winner)

@app.route('/move/<int:cell>')
def move(cell):
    board = session.get('board', [''] * 9)
    winner = session.get('winner', None)
    if winner or board[cell]:
        return redirect(url_for('index'))
    turn = session.get('turn', 'X')
    board[cell] = turn
    session['board'] = board
    session['turn'] = 'O' if turn == 'X' else 'X'
    session['winner'] = check_winner(board)
    return redirect(url_for('index'))

@app.route('/reset')
def reset():
    session['board'] = [''] * 9
    session['turn'] = 'X'
    session['winner'] = None
    return redirect(url_for('index'))

def check_winner(board):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    for a, b, c in wins:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if all(board):
        return 'Draw'
    return None

if __name__ == '__main__':
    app.run(debug=True)
