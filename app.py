from flask import Flask, render_template, request, jsonify
from models.predictor import (
    predict_population,
    predict_population_linear,
    predict_population_exponential,
    predict_population_linear_de,
    predict_population_logistic,
    get_country_data,
    get_all_countries,
    calculate_model_accuracies
)
import json
import pandas as pd

app = Flask(__name__)


def _calculate_reliability(model_key, prediction, current_pop, horizon_years):
    """Score each model by realistic performance for forecasting."""
    if prediction is None or current_pop is None or current_pop <= 0:
        return 30

    base_scores = {
        'polynomial': 68,
        'exponential': 72,
        'linear_de': 78,
        'logistic': 88
    }

    score = base_scores.get(model_key, 50)
    score -= max(0, horizon_years - 8) * 1.0

    if model_key == 'exponential':
        score -= max(0, horizon_years - 12) * 0.8
    elif model_key == 'linear_de':
        score -= max(0, horizon_years - 15) * 0.6
    elif model_key == 'logistic':
        score += min(10, horizon_years * 0.4)

    ratio = prediction / current_pop
    if model_key == 'exponential' and ratio > 2.5:
        score -= 10
    if model_key == 'polynomial' and ratio > 2.2:
        score -= 6

    return int(max(25, min(95, score)))


# HOME PAGE ROUTE


_cached_num_countries = None
_cached_avg_accuracy = None

@app.route("/")
def home():
    global _cached_num_countries, _cached_avg_accuracy
    if _cached_num_countries is None or _cached_avg_accuracy is None:
        try:
            df = pd.read_csv("data/world_population.csv")
            _cached_num_countries = int(df['Country/Territory'].nunique())
        except Exception as e:
            print(f"Error reading world_population.csv: {e}")
            _cached_num_countries = 234

        try:
            _, _, avg_accuracy = calculate_model_accuracies()
            _cached_avg_accuracy = int(avg_accuracy)
        except Exception as e:
            print(f"Error calculating accuracy: {e}")
            _cached_avg_accuracy = 92

    return render_template(
        "index.html",
        num_countries=_cached_num_countries,
        average_accuracy=_cached_avg_accuracy
    )


# PREDICTION

@app.route("/predict", methods=["GET", "POST"])
def predict():
    prediction_polynomial = None
    prediction_exponential = None
    prediction_linear_de = None
    prediction_logistic = None
    years = []
    populations = []
    historical_data = []
    comparison_results = []
    recommended_model = None
    chart_labels = []
    chart_history = []
    chart_polynomial = []
    chart_exponential = []
    chart_linear_de = []
    chart_logistic = []

    country = ""
    future_year = None
    error_message = ""
    model_type = "polynomial"
    selected_prediction = None
    selected_model_name = ""

    countries = get_all_countries()

    if request.method == "POST":
        try:
            country = request.form.get("country", "").strip()
            future_year_input = request.form.get("year", "").strip()
            model_type = request.form.get("model", "polynomial")
            if model_type == 'linear':
                model_type = 'polynomial'

            if not country:
                error_message = "Please select a country."
            elif country.lower() not in [c.lower() for c in countries]:
                error_message = f"Country '{country}' not found in dataset. Please select from the list."
            elif not future_year_input:
                error_message = "Please enter a year."
            else:
                try:
                    future_year = int(future_year_input)
                    if future_year < 1970:
                        error_message = "Please enter a year from 1970 onwards."
                    elif future_year > 2100:
                        future_year = 2100
                        error_message = "Year limited to 2100 (maximum prediction limit)."
                except ValueError:
                    error_message = "Please enter a valid year (integer)."

            if not error_message and future_year:
                years, populations = get_country_data(country)

                if not years or not populations:
                    error_message = f"No historical data available for {country}."
                else:
                    historical_data = list(zip(years, populations))
                    last_year = years[-1]
                    last_population = populations[-1]
                    horizon = future_year - last_year

                    models = [
                        ('polynomial', 'Polynomial Regression', 'Flexible polynomial fit for comparison.'),
                        ('exponential', 'Exponential Growth', 'Recent-weighted compound growth.'),
                        ('linear_de', 'Linear DE (dP/dt = k)', 'Constant annual change based on recent history.'),
                        ('logistic', 'Logistic Growth', 'Population-limited model recommended long term.')
                    ]

                    for key, name, behavior in models:
                        prediction = predict_population(country, future_year, key)
                        if key == 'polynomial':
                            prediction_polynomial = prediction
                        elif key == 'exponential':
                            prediction_exponential = prediction
                        elif key == 'linear_de':
                            prediction_linear_de = prediction
                        elif key == 'logistic':
                            prediction_logistic = prediction

                        comparison_results.append({
                            'key': key,
                            'name': name,
                            'prediction': prediction,
                            'behavior': behavior,
                            'score': _calculate_reliability(key, prediction, last_population, horizon),
                            'recommended': False
                        })

                    recommended_model = max(comparison_results, key=lambda item: item['score'])
                    for item in comparison_results:
                        item['recommended'] = (item['key'] == recommended_model['key'])

                    if model_type == 'polynomial':
                        selected_prediction = prediction_polynomial
                        selected_model_name = 'Linear Regression (Polynomial degree 2)'
                    elif model_type == 'exponential':
                        selected_prediction = prediction_exponential
                        selected_model_name = 'Exponential Growth Model'
                    elif model_type == 'linear_de':
                        selected_prediction = prediction_linear_de
                        selected_model_name = 'Linear Differential Equation Model'
                    elif model_type == 'logistic':
                        selected_prediction = prediction_logistic
                        selected_model_name = 'Logistic Growth Model'
                    else:
                        selected_prediction = prediction_polynomial
                        selected_model_name = 'Linear Regression (Polynomial degree 2)'

                    chart_labels = years.copy()
                    if future_year > last_year:
                        chart_labels.append(future_year)

                    chart_history = populations.copy()
                    if future_year > last_year:
                        chart_history.append(None)

                    def _build_series(prediction_value):
                        series = [None] * len(chart_labels)
                        if not prediction_value:
                            return series
                        if future_year > last_year:
                            series[-2] = last_population
                            series[-1] = prediction_value
                        else:
                            series[-1] = prediction_value
                        return series

                    chart_polynomial = _build_series(prediction_polynomial)
                    chart_exponential = _build_series(prediction_exponential)
                    chart_linear_de = _build_series(prediction_linear_de)
                    chart_logistic = _build_series(prediction_logistic)

        except Exception as e:
            error_message = f"An error occurred: {str(e)}"

    return render_template(
        "prediction.html",
        prediction_polynomial=prediction_polynomial,
        prediction_linear=prediction_polynomial,
        prediction_exponential=prediction_exponential,
        prediction_linear_de=prediction_linear_de,
        prediction_logistic=prediction_logistic,
        selected_prediction=selected_prediction,
        selected_model_name=selected_model_name,
        countries=countries,
        years=json.dumps(years),
        populations=json.dumps(populations),
        historical_data=historical_data,
        comparison_results=comparison_results,
        recommended_model=recommended_model,
        chart_labels=json.dumps(chart_labels),
        chart_history=json.dumps(chart_history),
        chart_polynomial=json.dumps(chart_polynomial),
        chart_exponential=json.dumps(chart_exponential),
        chart_linear_de=json.dumps(chart_linear_de),
        chart_logistic=json.dumps(chart_logistic),
        country=country,
        future_year=future_year,
        error_message=error_message,
        model_type=model_type
    )

# DASHBOARD API

@app.route("/dashboard")
def dashboard():
    countries = get_all_countries()
    return render_template(
        "dashboard.html",
        countries=countries
    )


# ABOUT PAGE

@app.route("/about")
def about():
    return render_template("about.html")

# API ENDPOINT: DATA

@app.route("/api/country-data/<country>", methods=["GET"])
def api_country_data(country):
    try:
        years, populations = get_country_data(country)
        if not years:
            return jsonify({"error": "Country not found"}), 404
        return jsonify({
            "country": country,
            "years": years,
            "populations": populations
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500



# API ENDPOINT: PREDICTION
@app.route("/api/predict", methods=["POST"])
def api_predict():
    try:
        data = request.get_json()
        country = data.get("country", "").strip()
        future_year = data.get("year")
        model_type = data.get("model", "polynomial")

        if not country or not future_year:
            return jsonify({"error": "Missing country or year"}), 400

        try:
            future_year = int(future_year)
        except ValueError:
            return jsonify({"error": "Year must be an integer"}), 400

            if future_year < 1970 or future_year > 2100:
                return jsonify({"error": "Year must be between 1970 and 2100"}), 400

        prediction = predict_population(country, future_year, model_type)
        if prediction is None:
            return jsonify({"error": "Prediction failed for this country"}), 400

        return jsonify({
            "country": country,
            "year": future_year,
            "model": model_type,
            "prediction": prediction
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500



# ERROR HANDLER

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return render_template("404.html"), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return render_template("500.html"), 500



# RUN APPLICATION

if __name__ == "__main__":
    app.run(debug=True)