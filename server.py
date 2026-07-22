from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "🚀 Space Defender"


if __name__ == "__main__":
    app.run(debug=True)
