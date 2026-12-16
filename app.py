from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

SIZE = 20
WIN = 4

def new_game():
    return {"size": SIZE, "board": [""] * (SIZE * SIZE),
            "turn": "X", "winner": None, "line": [], "last": None}


game = new_game()


def check_win(board, index):
    r, c = divmod(index, SIZE)
    player = board[index]
    for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
        line = [index]
        for sign in (1, -1):
            nr, nc = r + dr * sign, c + dc * sign
            while 0 <= nr < SIZE and 0 <= nc < SIZE and board[nr * SIZE + nc] == player:
                line.append(nr * SIZE + nc)
                nr += dr * sign
                nc += dc * sign
        if len(line) >= WIN:
            return line
    return []


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state")
def state():
    return jsonify(game)


@app.route("/api/move", methods=["POST"])
def move():
    i = request.get_json().get("index")
    if game["winner"] or not isinstance(i, int) or not 0 <= i < SIZE * SIZE or game["board"][i]:
        return jsonify(game)
    game["board"][i] = game["turn"]
    game["last"] = i
    line = check_win(game["board"], i)
    if line:
        game["winner"], game["line"] = game["turn"], line
    elif all(game["board"]):
        game["winner"] = "Hòa"
    else:
        game["turn"] = "O" if game["turn"] == "X" else "X"
    return jsonify(game)


@app.route("/api/reset", methods=["POST"])
def reset():
    game.update(new_game())
    return jsonify(game)


if __name__ == "__main__":
    app.run(debug=True)