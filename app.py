from flask import Flask
import os

app = Flask(__name__)
PORT = int(os.environ.get("PORT", 5000))


@app.route("/", methods=["GET", "POST"])
def index():
    return "<h1>Hello World!</h1>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
