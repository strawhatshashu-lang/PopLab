# 🌍 PopLab - Population Prediction System

A Flask-based web application for predicting future population trends using machine learning algorithms. Built for college project requirements with support for multiple prediction models.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Dataset](#dataset)
- [Prediction Models](#prediction-models)
- [API Endpoints](#api-endpoints)
- [Usage Guide](#usage-guide)
- [File Descriptions](#file-descriptions)
- [Key Changes from Original](#key-changes-from-original)

---

## ✨ Features

✅ **Dual Prediction Models**
- Linear Regression with polynomial features (degree 2)
- Exponential Growth Model (natural growth equation)

✅ **Dynamic Country Selection**
- Support for 15+ countries from the Kaggle dataset
- Case-insensitive country name matching

✅ **Comprehensive Error Handling**
- Validates country names and year inputs
- Graceful fallback for invalid or missing data
- User-friendly error messages

✅ **Rich Data Visualization**
- Interactive Chart.js plots
- Historical population trends
- Predicted future data points

✅ **Responsive Web Interface**
- Mobile-friendly design
- Dark theme UI
- Modern Bootstrap-style components

✅ **RESTful API**
- JSON endpoints for programmatic access
- Easy integration with other applications

---

## 📁 Project Structure

```
poplab/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── Procfile                        # Heroku deployment config
├── README.md                       # Project documentation
│
├── data/
│   ├── world_population_kaggle.csv # New Kaggle dataset (wide format)
│   └── population.csv              # Old dataset (for reference)
│
├── models/
│   └── predictor.py                # ML models and data processing
│
├── static/
│   ├── css/
│   │   └── style.css               # Stylesheet
│   └── js/
│       └── script.js               # Frontend JavaScript
│
└── templates/
    ├── index.html                  # Home page
    ├── prediction.html             # Prediction interface & results
    ├── dashboard.html              # Dashboard view
    └── about.html                  # About page
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository
```bash
cd "c:\Users\02rak\OneDrive\Desktop\maths app\poplab"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

---

## 📊 Dataset

### Kaggle Dataset Structure

The new dataset (`world_population_kaggle.csv`) uses a **wide format** with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Rank | Country ranking by population | 1 |
| CCA3 | ISO 3-letter country code | IND |
| Country/Territory | Full country name | India |
| Capital | Capital city | New Delhi |
| Continent | Continental region | Asia |
| 2022 Population | Population in 2022 | 1417173173 |
| 2020 Population | Population in 2020 | 1396171172 |
| 2015 Population | Population in 2015 | 1310152403 |
| 2010 Population | Population in 2010 | 1234281170 |
| 2000 Population | Population in 2000 | 1042062000 |
| 1990 Population | Population in 1990 | 846302000 |
| 1980 Population | Population in 1980 | 696783000 |
| 1970 Population | Population in 1970 | 553579000 |
| Area (km²) | Country area | 3287590 |
| Density (per km²) | Population density | 431.35 |
| Growth Rate | Annual growth rate (%) | 0.81 |
| World Population Percentage | % of world population | 17.86 |

### Data Transformation

The `load_population_data()` function automatically converts the wide format to long format:

**Wide Format (CSV):**
```
Country/Territory, 2022 Population, 2020 Population, 2015 Population, ...
India, 1417173173, 1396171172, 1310152403, ...
```

**Long Format (Internal):**
```
Country, Year, Population
India, 2022, 1417173173
India, 2020, 1396171172
India, 2015, 1310152403
...
```

---

## 🧮 Prediction Models

### 1. Linear Regression with Polynomial Features

**Mathematical Formula:**
$$P(t) = w_0 + w_1 \cdot t + w_2 \cdot t^2$$

Where:
- $P(t)$ = Predicted population at time $t$
- $w_0, w_1, w_2$ = Learned coefficients
- $t$ = Year

**Implementation:**
```python
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(years)
model = LinearRegression()
model.fit(X_poly, populations)
```

**Advantages:**
- ✅ Flexible curve fitting
- ✅ Good for capturing trends
- ✅ Computationally efficient
- ✅ Works well for mid-range predictions

**Best for:** Countries with non-linear growth patterns

---

### 2. Exponential Growth Model

**Mathematical Formula:**
$$P(t) = P_0 \cdot e^{r(t-t_0)}$$

Where:
- $P(t)$ = Population at time $t$
- $P_0$ = Initial population (at $t_0$)
- $r$ = Growth rate (coefficient)
- $t$ = Target year
- $t_0$ = Initial year

**Implementation:**
```python
# Log-linear regression to find growth rate
log_populations = np.log(populations)
model = LinearRegression()
model.fit(years, log_populations)
r = model.coef_[0]  # Growth rate

# Prediction
prediction = P0 * np.exp(r * (future_year - initial_year))
```

**Advantages:**
- ✅ Based on natural growth principles
- ✅ Better for rapidly growing populations
- ✅ Reflects real-world demographic trends
- ✅ Good for long-term predictions

**Best for:** Countries with consistent growth/decline patterns

---

## 📡 API Endpoints

### 1. Get Prediction (HTML Form)
**Route:** `/predict`  
**Method:** GET, POST  
**Parameters:**
- `country` (string): Country name
- `year` (integer): Target year (1970-2100)
- `model` (string): "linear" or "exponential"

**Response:** HTML page with results and chart

---

### 2. Get Country Data (JSON API)
**Route:** `/api/country-data/<country>`  
**Method:** GET

**Example Request:**
```
GET /api/country-data/India
```

**Example Response:**
```json
{
  "country": "India",
  "years": [1970, 1980, 1990, 2000, 2010, 2015, 2020, 2022],
  "populations": [553579000, 696783000, 846302000, 1042062000, 1234281170, 1310152403, 1396171172, 1417173173]
}
```

---

### 3. Make Prediction (JSON API)
**Route:** `/api/predict`  
**Method:** POST  
**Content-Type:** application/json

**Example Request:**
```json
{
  "country": "India",
  "year": 2050,
  "model": "exponential"
}
```

**Example Response:**
```json
{
  "country": "India",
  "year": 2050,
  "model": "exponential",
  "prediction": 1638942300
}
```

---

## 📖 Usage Guide

### Via Web Interface

1. **Visit the Home Page**
   - Navigate to `http://localhost:5000`
   - Click "Make Prediction"

2. **Select Country**
   - Choose from the dropdown list of 15+ countries
   - Countries are sorted alphabetically

3. **Choose Prediction Model**
   - **Linear Regression**: Good for general trends
   - **Exponential Growth**: Better for consistent growth patterns

4. **Enter Target Year**
   - Year must be between 1970 and 2100
   - If year > 2100, it's automatically capped at 2100

5. **View Results**
   - See predicted population in cards
   - View historical data table
   - Interactive chart shows trend

### Via API

**Using Python:**
```python
import requests

response = requests.post('http://localhost:5000/api/predict', 
    json={
        'country': 'India',
        'year': 2050,
        'model': 'exponential'
    })

prediction = response.json()
print(f"Predicted population: {prediction['prediction']:,}")
```

**Using cURL:**
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"country":"India","year":2050,"model":"exponential"}'
```

---

## 📝 File Descriptions

### `app.py` - Main Application

**Key Functions:**

| Function | Purpose |
|----------|---------|
| `home()` | Render home page |
| `predict()` | Handle prediction requests (HTML form) |
| `api_predict()` | Handle prediction API (JSON) |
| `api_country_data()` | Retrieve historical data for charts |
| `dashboard()` | Display country dashboard |
| `about()` | Show about page |

**Key Validations:**
- Country name case-insensitive matching
- Year range validation (1970-2100)
- Empty input detection
- Error message generation

---

### `models/predictor.py` - ML Models & Data Processing

**Key Functions:**

| Function | Purpose | Returns |
|----------|---------|---------|
| `load_population_data()` | Transform wide CSV to long format | DataFrame |
| `predict_population_linear()` | Polynomial regression prediction | int |
| `predict_population_exponential()` | Exponential growth prediction | int |
| `get_country_data()` | Retrieve historical data | (years[], pops[]) |
| `get_all_countries()` | List available countries | list |

**Data Transformation Logic:**
1. Read CSV with year columns
2. Extract year from column name
3. Convert to long format (Country, Year, Population)
4. Sort by Country and Year
5. Return clean DataFrame

---

### `templates/prediction.html` - Prediction Interface

**Key Features:**

✨ **Form Section**
- Country dropdown (dynamically populated)
- Model selection (radio buttons)
- Year input field (with validation)

📊 **Results Section**
- Dual result cards (linear & exponential)
- Formatted numbers with thousand separators
- Interactive Chart.js visualization
- Historical data table

🎨 **Styling**
- Dark theme (#020617 background)
- Blue accent color (#2563eb)
- Responsive grid layout
- Mobile-friendly design

---

## 🔄 Key Changes from Original

### Dataset Changes

| Aspect | Original | Updated |
|--------|----------|---------|
| **File** | `population.csv` | `world_population_kaggle.csv` |
| **Format** | Long (Country, Year, Population) | Wide (Year columns) |
| **Countries** | Limited | 15+ countries |
| **Years** | 2010-2023 | 1970-2022 |
| **Processing** | Direct loading | Transformation required |

### Code Changes

**predictor.py:**
- ✅ Added `load_population_data()` for CSV transformation
- ✅ Added `predict_population_exponential()` for growth model
- ✅ Renamed `predict_population()` → `predict_population_linear()`
- ✅ Added `get_all_countries()` function
- ✅ Comprehensive error handling & validation
- ✅ Added detailed documentation & comments

**app.py:**
- ✅ Updated imports for new predictor functions
- ✅ Added error handling & validation
- ✅ Support for model selection (linear/exponential)
- ✅ Added REST API endpoints (`/api/predict`, `/api/country-data/<country>`)
- ✅ Better error messages & success feedback
- ✅ Validation for country names & years

**prediction.html:**
- ✅ Complete UI redesign
- ✅ Model selection interface
- ✅ Dual result cards
- ✅ Historical data table
- ✅ Better error/success messages
- ✅ Improved chart styling
- ✅ Mobile-responsive layout
- ✅ Enhanced accessibility

---

## 🐛 Error Handling

### Handled Scenarios

| Error | Message | Solution |
|-------|---------|----------|
| Country not found | "Country '[name]' not found..." | Show country list |
| No historical data | "No historical data available..." | Select different country |
| Invalid year | "Please enter a valid year..." | Enter integer 1970-2100 |
| Year too high | "Year limited to 2100..." | Auto-cap at 2100 |
| Missing inputs | "Please select a country/year" | Fill all fields |
| Prediction failed | "Prediction failed. Insufficient data..." | Ensure sufficient historical points |

---

## 📚 Dependencies

All dependencies are listed in `requirements.txt`:

```
Flask==3.1.2              # Web framework
pandas==3.0.3             # Data manipulation
numpy==2.4.1              # Numerical computing
scikit-learn==1.8.0       # Machine learning
```

---

## 🎓 Learning Points

This project demonstrates:

1. **Data Engineering**: CSV transformation from wide to long format
2. **Machine Learning**: Linear regression and exponential growth modeling
3. **Web Development**: Flask routing, templating, and form handling
4. **API Design**: RESTful endpoints for data access
5. **Error Handling**: Comprehensive validation and user feedback
6. **Frontend Development**: Interactive charts with Chart.js
7. **UI/UX**: Responsive dark theme design

---

## 🚀 Future Enhancements

Potential improvements:

- [ ] Add more prediction models (ARIMA, Prophet)
- [ ] User authentication & saved predictions
- [ ] Export predictions to PDF/CSV
- [ ] Multi-country comparison charts
- [ ] Historical accuracy metrics
- [ ] Real-time data updates from APIs
- [ ] Machine learning model performance dashboard

---

## 📄 License

This project is created for educational purposes as part of a college assignment.

---

## ✍️ Author

**Your Name** - Population Prediction System Developer

---

## 🤝 Support

For issues or questions:
1. Check the error message for guidance
2. Verify country name in dataset
3. Ensure year is within 1970-2100 range
4. Check console for detailed error logs

---

**Last Updated:** May 24, 2026  
**Version:** 2.0 (Kaggle Dataset Update)
