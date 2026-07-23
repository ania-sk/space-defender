from flask import Flask, render_template, request
from nasa_api import fetch_asteroids, format_asteroid_list, sort_asteroids_by_distance
from datetime import date

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    selected_date = date.today().isoformat()

    if request.method == "POST":
        selected_date = request.form['date']

    asteroids = fetch_asteroids(selected_date)
    asteroid_list = format_asteroid_list(asteroids)
    asteroid_list = sort_asteroids_by_distance(asteroid_list)

    return render_template('index.html', asteroid_list=asteroid_list, selected_date=selected_date)


if __name__ == "__main__":
    app.run(debug=True)
