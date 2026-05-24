from flask import Flask, render_template, request
from models.predictor import predict_population, get_country_data
import pandas as pd
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["GET","POST"])
def predict():

    prediction = None
    years = []
    populations = []
    country = ""

    data = pd.read_csv("data/population.csv")

    countries = sorted(data["Country"].unique())

    if request.method == "POST":

        country = request.form["country"]

        future_year = int(request.form["year"])
        if future_year > 2100:
            future_year = 2100

        prediction = predict_population(country, future_year)

        years, populations = get_country_data(country)

        years.append(future_year)
        populations.append(prediction)

    return render_template(

        "prediction.html",

        prediction=prediction,

        countries=countries,

        years=json.dumps(years),

        populations=json.dumps(populations),

        country=country

    )

@app.route("/dashboard")
def dashboard():

    data = pd.read_csv("data/population.csv")

    countries = data["Country"].unique()

    return render_template(
        "dashboard.html",
        countries=countries
    )

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)