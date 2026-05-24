import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures


# =========================
# PREDICT FUTURE POPULATION
# =========================

def predict_population(country, future_year):

    # Load CSV
    data = pd.read_csv("data/population.csv")

    # Filter country data
    country_data = data[data["Country"] == country]

    # X = Years
    X = country_data["Year"].values.reshape(-1, 1)

    # y = Population
    y = country_data["Population"].values

    # Polynomial transformation
    poly = PolynomialFeatures(degree=2)

    X_poly = poly.fit_transform(X)

    # Train model
    model = LinearRegression()

    model.fit(X_poly, y)

    # Predict future
    future = poly.transform([[future_year]])

    prediction = model.predict(future)

    # Prevent negative population
    prediction = max(prediction[0], 0)

    return int(prediction)


# =========================
# GET COUNTRY DATA
# =========================

def get_country_data(country):

    data = pd.read_csv("data/population.csv")

    country_data = data[data["Country"] == country]

    years = country_data["Year"].tolist()

    populations = country_data["Population"].tolist()

    return years, populations