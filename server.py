from flask import Flask, render_template, request
from nasa_api import fetch_asteroids, format_asteroid_list, sort_asteroids, get_top_asteroids, get_statistics
from datetime import date, datetime
from exceptions import NASAApiError

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    selected_date = date.today().isoformat()
    sort_option = "distance"
    api_error = None

    sorted_asteroid_list = []
    top_asteroids = {}
    statistics = {}

    if request.method == "POST":
        selected_date = request.form.get('date') or selected_date
        sort_option = request.form.get('sort', 'distance')

    try:
        asteroids = fetch_asteroids(selected_date)
        asteroid_list = format_asteroid_list(asteroids)
        top_asteroids = get_top_asteroids(asteroid_list)
        sorted_asteroid_list = sort_asteroids(asteroid_list, sort_option)
        statistics = get_statistics(asteroid_list)

    except NASAApiError:
        api_error = "NASA data is temporarily unavailable. Please try again later."

    return render_template(
        'index.html',
        sorted_asteroid_list=sorted_asteroid_list,
        selected_date=selected_date,
        sort_option=sort_option,
        statistics=statistics,
        top_asteroids=top_asteroids,
        api_error=api_error)


@app.errorhandler(500)
def internal_error(error):
    return render_template(
        "error.html",
        message="Something went wrong."
    ), 500


@app.errorhandler(404)
def page_not_found(error):
    return render_template(
        "error.html",
        message="The page you are looking for does not exist."
    ), 404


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
    app.run(debug=False)
