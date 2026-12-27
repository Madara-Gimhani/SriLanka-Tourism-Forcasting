# Sri Lanka Tourism Forecasting

**An End-to-End Data Analytics, Time Series Forecasting, and Power BI Dashboard Project using Python**

## Project Overview

This project analyses monthly tourist arrivals to Sri Lanka from January 2020 to September 2026 using data published by the Sri Lanka Tourism Development Authority (SLTDA).

The project focuses on understanding tourism trends, identifying seasonal patterns, examining the impact of the COVID-19 pandemic, and forecasting future tourist arrivals using time series forecasting techniques.

Python was used for data cleaning, preprocessing, data integration, exploratory data analysis, statistical analysis, and forecasting model development. An interactive Power BI dashboard was also developed to communicate key analytical findings through visualisations and interactive filters.

The project follows an end-to-end data analytics workflow, from raw data preparation to forecasting and dashboard development.

## Project Objectives

- Clean and preprocess annual tourist arrival datasets from 2020 to 2026.
- Integrate multiple annual datasets into structured country-level and monthly datasets.
- Explore overall tourism trends and seasonal patterns.
- Analyse the impact of COVID-19 on tourist arrivals and the subsequent recovery.
- Examine stationarity and autocorrelation using time series analysis techniques.
- Develop and evaluate baseline and statistical forecasting models.
- Generate a 12-month forecast of future tourist arrivals.
- Develop an interactive Power BI dashboard to communicate analytical findings.

## Dataset Description

**Data Source:** Sri Lanka Tourism Development Authority (SLTDA)

**Study Period:** January 2020 – September 2026

The project uses seven annual Excel datasets containing monthly tourist arrivals by country of origin.

After data cleaning and integration, two main analytical datasets were generated:

| Dataset | Description |
|---|---|
| `tourism_country_monthly.csv` | Monthly tourist arrivals by country |
| `tourism_monthly_totals.csv` | Aggregated monthly tourist arrivals |

The country-level dataset contains 15,444 records, while the aggregated monthly dataset contains 81 monthly observations.

Two country-level missing observations were retained as missing values rather than being automatically replaced with zero.

The original raw Excel files are maintained separately and are not included in the GitHub repository.

## Technologies and Tools

- **Python** – Main programming language
- **Pandas** – Data cleaning, preprocessing, and integration
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualisation
- **Statsmodels** – Time series analysis and forecasting
- **Microsoft Power BI** – Interactive dashboard development and data visualisation
- **Power Query (M)** – Data transformation and preparation in Power BI
- **DAX** – Measures, calculations, and dynamic filtering
- **PyCharm** – Development environment
- **Git and GitHub** – Version control and project management

## Project Workflow

### 1. Data Cleaning and Preprocessing

- Inspected seven annual Excel datasets.
- Standardised column names and monthly labels.
- Converted relevant columns into appropriate data types.
- Identified and handled missing values.
- Checked duplicate and inconsistent records.
- Validated cleaned datasets.

### 2. Data Integration

- Transformed annual datasets from wide format to long format.
- Combined country-level monthly records.
- Generated aggregated monthly tourist arrival totals.
- Created structured CSV files for further analysis.

### 3. Exploratory Data Analysis (EDA)

- Analysed monthly and yearly tourist arrival trends.
- Examined long-term trends using a 12-month moving average.
- Investigated monthly seasonal patterns.
- Calculated descriptive statistics.
- Identified major tourist source countries.
- Examined country-level arrival trends.

### 4. COVID-19 Impact Analysis

The study period was divided into three phases:

- **Pre-COVID:** January 2020 – March 2020
- **COVID Impact:** April 2020 – December 2021
- **Recovery:** January 2022 – September 2026

Average monthly tourist arrivals were compared across these three periods to understand the impact of the pandemic and the subsequent recovery.

### 5. Time Series Analysis

- Performed additive time series decomposition.
- Conducted Augmented Dickey-Fuller (ADF) stationarity tests.
- Applied first-order differencing.
- Examined seasonal differencing with a 12-month period.
- Analysed ACF and PACF plots.

### 6. Model Development and Evaluation

Five forecasting approaches were evaluated:

- Naive Model
- Seasonal Naive Model
- ARIMA (1,1,1)
- SARIMA (1,1,1)(1,1,1,12)
- SARIMA (1,1,1)(0,0,1,12)

Models were evaluated using Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE), using a time-based training and testing approach.

### 7. Forecasting

The Seasonal Naive model was selected based on its performance on the 12-month test dataset.

A 12-month forecast was generated for October 2026 – September 2027.

### 8. Power BI Dashboard Development

An interactive Power BI dashboard was developed to present the key findings of the analysis.

The dashboard includes:

- **KPI Cards:** Total tourist arrivals, average monthly arrivals, highest monthly arrivals, and number of source countries.
- **Monthly Tourist Arrivals Trend:** Visualises historical monthly arrivals.
- **Top 10 Source Countries:** Highlights the leading tourist source markets.
- **Average Tourist Arrivals by Month:** Presents monthly seasonal patterns.
- **Actual vs Forecast:** Compares historical arrivals with forecasted values.
- **Interactive Slicers:** Allows users to filter the dashboard by year, month, and country.

Power Query was used for data transformation, while DAX measures were developed for calculations and dynamic Top 10 analysis.

The dashboard is included in the `PowerBI/` folder in both `.pbix` and `.pdf` formats.

## Key Findings

- Tourist arrivals experienced a substantial decline during the COVID-19 period.
- A general recovery trend was observed from 2022 onwards.
- December, January, and February recorded relatively high average monthly arrivals during the recovery period.
- May and June showed comparatively lower monthly averages.
- India was the largest source market, followed by the United Kingdom and the Russian Federation.
- The top 10 source countries accounted for approximately 68.49% of recorded arrivals in the integrated country-level dataset.
- The original monthly time series was found to be non-stationary based on the ADF test.
- First differencing resulted in a stationary series according to the ADF test.

## Forecasting Model Performance

The following table presents the evaluation results obtained from the 12-month test dataset.

| Model | MAE | RMSE |
|---|---:|---:|
| Naive | 47,152.50 | 62,228.32 |
| Seasonal Naive | 21,099.25 | 25,662.05 |
| ARIMA (1,1,1) | 48,517.28 | 63,833.88 |
| SARIMA (1,1,1)(1,1,1,12) | 26,947.49 | 33,570.66 |
| SARIMA (1,1,1)(0,0,1,12) | 37,593.28 | 49,280.65 |

The Seasonal Naive model achieved the lowest MAE and RMSE among the five evaluated approaches.

## Forecast Results

The selected model generated monthly tourist arrival estimates for October 2026 to September 2027.

Selected forecast values:

| Month | Forecast Arrivals |
|---|---:|
| December 2026 | 258,928 |
| January 2027 | 277,327 |
| February 2027 | 279,328 |
| May 2027 | 145,745 |
| June 2027 | 124,551 |

The forecast indicates that the historical seasonal pattern is expected to continue, with relatively higher arrivals around December to February and lower arrivals around April to June.

These forecasts are point estimates based on the most recent annual seasonal pattern and should not be interpreted as guaranteed future arrivals.

## Power BI Dashboard

The completed dashboard provides an interactive overview of Sri Lanka's tourism performance, source markets, seasonal patterns, and forecast results.

**Dashboard files:**

- `PowerBI/SriLanka_Tourism_Analysis_Final.pbix` – Editable Power BI project file.
- `PowerBI/SriLanka_Tourism_Dashboard.pdf` – Exported dashboard report.

## Project Report

The project report provides a detailed explanation of the complete analytical workflow, including data preparation, exploratory data analysis, COVID-19 impact analysis, time series modelling, forecasting results, and Power BI dashboard development.

The report is available in the `Report/` directory in both PDF and Word formats.

## Project Structure

```text
SriLanka-Tourism-Forcasting/
│
├── data/
│   ├── Raw/                         # Original datasets (not included)
│   └── Processed/
│       ├── tourism_2020_cleaned.csv
│       ├── tourism_2021_cleaned.csv
│       ├── tourism_2022_cleaned.csv
│       ├── tourism_2023_cleaned.csv
│       ├── tourism_2024_cleaned.csv
│       ├── tourism_2025_cleaned.csv
│       ├── tourism_2026_cleaned.csv
│       ├── tourism_country_monthly.csv
│       ├── tourism_monthly_totals.csv
│       └── tourism_arrivals_forecast.csv
│
├── PowerBI/
│   ├── Sri_Lanka_Tourism_Dashboard.pbix
│   └── Sri_Lanka_Tourism_Dashboard.pdf
│
├── python_files/
│   ├── data_understanding.py
│   ├── data_integration.py
│   ├── time_series_eda.py
│   ├── country_level_eda.py
│   ├── covid_impact_analysis.py
│   ├── missing_value_analysis.py
│   ├── time_series_analysis.py
│   ├── model_development.py
│   ├── forecast_visualization.py
│   └── validate_dashboard.py
│
├── Report/
│   ├── SriLanka_Tourism_Project_Report.pdf
│   └── SriLanka_Tourism_Project_Report.docx
│
└── README.md
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/Madara-Gimhani/SriLanka-Tourism-Forcasting.git
```

2. Navigate to the project directory:

```bash
cd SriLanka-Tourism-Forcasting
```

3. Install the required Python libraries:

```bash
pip install pandas numpy matplotlib statsmodels
```

4. Obtain the original annual Excel datasets from the Sri Lanka Tourism Development Authority (SLTDA) and place them in the `data/Raw/` directory.

5. Run the Python scripts in the appropriate workflow order, starting with data understanding and cleaning, followed by integration, EDA, time series analysis, model development, and forecasting.

6. Open the Power BI `.pbix` file in Microsoft Power BI Desktop to explore the interactive dashboard.

**Note:** The processed datasets and project outputs are included in the repository. The original raw Excel datasets are maintained separately and are required to reproduce the complete workflow from the beginning.

## Limitations

- The available dataset covers January 2020 to September 2026, limiting long-term historical analysis.
- Two country-level observations were missing and retained as missing values in the original cleaned datasets.
- Linear interpolation was used on temporary series for selected time series analysis and forecasting workflows.
- The Seasonal Naive model assumes that the most recent annual seasonal pattern will continue.
- Model evaluation was based on a 12-month test period.
- The selected forecasting approach does not provide statistical prediction intervals.
- External variables such as exchange rates, economic indicators, and flight capacity were not incorporated.
- Forecasts are based on historical patterns and may not capture unexpected future events or structural changes.

## Future Improvements

- Incorporate external economic and tourism-related variables.
- Evaluate forecasting models using multiple time-based validation periods.
- Explore additional statistical and machine learning forecasting approaches.
- Investigate probabilistic forecasting and prediction intervals.
- Update the forecasting model as new tourist arrival data becomes available.

## Author

**Madara Gimhani**

BSc (Hons) Information Technology and Management Undergraduate  
University of Colombo

GitHub: [Madara-Gimhani](https://github.com/Madara-Gimhani)

---

*This project was developed as an independent data analytics and time series forecasting portfolio project.*