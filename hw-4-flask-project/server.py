from dotenv import dotenv_values
from flask import Flask, jsonify, request

from controllers import operation

app = Flask(__name__)


@app.route("/")
def server_info():
    return "My server"

@app.route("/author")
def author():
    author = {
        "name": "Alina",
        "course": 2,
        "age": 19,
    }
    return jsonify(author)

@app.route("/sum")
def sum_numbers():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    result = operation(a, b)

    if result is None:
        return jsonify({"error": "a and b must be integers"}), 400

    return jsonify({"sum": result})

def get_port() -> int:
    config = dotenv_values(".env")
    return int(config.get("PORT", "5000"))


if __name__ == "__main__":
    app.run(debug=True, port=get_port())