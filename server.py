from flask import Flask, render_template
from nasa_api import fetch_asteroids

app = Flask(__name__)


@app.route("/")
def home():
    asteroids = fetch_asteroids("2026-07-23")
    return render_template('index.html', asteroids=asteroids)


if __name__ == "__main__":
    app.run(debug=True)
