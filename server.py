from flask import Flask, render_template, request
from nasa_api import fetch_asteroids, format_asteroid_list, sort_asteroids
from datetime import date

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    selected_date = date.today().isoformat()
    sort_option = "distance"

    if request.method == "POST":
        selected_date = request.form.get('date')
        sort_option = request.form.get('sort', 'distance')

    asteroids = fetch_asteroids(selected_date)
    asteroid_list = format_asteroid_list(asteroids)
    asteroid_list = sort_asteroids(asteroid_list, sort_option)

    return render_template('index.html', asteroid_list=asteroid_list, selected_date=selected_date, sort_option=sort_option)


@app.template_filter()
def number_format(value):
    return f"{value:,.0f}".replace(",", " ")


if __name__ == "__main__":
    app.run(debug=True)
