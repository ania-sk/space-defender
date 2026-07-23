from flask import Flask, render_template, request
from nasa_api import fetch_asteroids, format_asteroid_list, sort_asteroids, get_top_asteroids, get_statistics
from datetime import date, datetime

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    selected_date = date.today().isoformat()
    sort_option = "distance"

    if request.method == "POST":
        selected_date = request.form.get('date') or selected_date
        sort_option = request.form.get('sort', 'distance')

    asteroids = fetch_asteroids(selected_date)
    asteroid_list = format_asteroid_list(asteroids)
    top_asteroids = get_top_asteroids(asteroid_list)
    sorted_asteroid_list = sort_asteroids(asteroid_list, sort_option)
    statistics = get_statistics(asteroid_list)

    return render_template(
        'index.html',
        sorted_asteroid_list=sorted_asteroid_list,
        selected_date=selected_date,
        sort_option=sort_option,
        statistics=statistics,
        top_asteroids=top_asteroids)


@app.template_filter()
def number_format(value):
    return f"{value:,.0f}".replace(",", " ")


@app.template_filter()
def date_format(value):
    if not value:
        return ""

    date = datetime.strptime(value, "%Y-%m-%d")
    return date.strftime("%d.%m.%Y")


if __name__ == "__main__":
    app.run(debug=True)
