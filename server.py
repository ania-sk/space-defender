from flask import Flask, render_template
from nasa_api import fetch_asteroids, format_asteroid_list

app = Flask(__name__)


@app.route("/")
def home():
    asteroids = fetch_asteroids("2026-07-23")
    asteroid_list = format_asteroid_list(asteroids)

    return render_template('index.html', asteroid_list=asteroid_list)


if __name__ == "__main__":
    app.run(debug=True)
