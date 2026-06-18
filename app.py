from flask import Flask, render_template, request
import requests

app = Flask(__name__)

URL = "https://api.exchangerate-api.com/v4/latest/USD"

@app.route("/", methods=["GET", "POST"])
def home():

    rates = requests.get(URL).json()["rates"]

    currencies = sorted(rates.keys())

    result = None

    if request.method == "POST":

        amount = float(request.form["amount"])
        frm = request.form["from_currency"]
        to = request.form["to_currency"]

        result = amount / rates[frm] * rates[to]
        result = round(result, 2)

    return render_template(
        "index.html",
        currencies=currencies,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)