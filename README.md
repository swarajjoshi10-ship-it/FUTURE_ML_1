# Retail Sales Forecasting Project

## Project Overview
This project builds a retail sales forecasting pipeline designed to run in VS Code. It processes historical sales data, trains a time-series forecasting model using Facebook Prophet, and exports results suitable for a Power BI dashboard.

## Folder Structure
```
sales_forecasting_project/
├── data/
│   ├── raw/               # Raw input data (retail_sales.csv)
│   └── processed/         # Cleaned history and forecast outputs
├── notebooks/             # Analysis and orchestration notebook
├── src/                   # Python source code modules
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── forecasting_model.py
│   └── export_results.py
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## Setup Instructions

1.  **Environment Setup**:
    It is recommended to use a virtual environment.
    ```bash
    # Create virtual environment
    python -m venv venv
    
    # Activate virtual environment
    # Windows:
    .\venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Pipeline

You can run the pipeline by executing the notebook `notebooks/eda_and_forecasting.ipynb`.

1.  Open VS Code.
2.  Open `notebooks/eda_and_forecasting.ipynb`.
3.  Select your Python kernel (ensure it points to your virtual environment).
4.  Run all cells.

The pipeline will:
1.  Load raw data from `data/raw/retail_sales.csv`.
2.  Clean and aggregate data to monthly level.
3.  Train a Prophet forecasting model.
4.  Generate forecasts for the next 12 months.
5.  Export two CSV files to `data/processed/`:
    -   `historical_sales.csv`: Cleaned historical data.
    -   `sales_forecast.csv`: Forecast data with confidence intervals.

## Power BI Integration

To build the dashboard in Power BI:

1.  **Get Data**: Select **Text/CSV** and import `data/processed/historical_sales.csv` and `data/processed/sales_forecast.csv`.
2.  **Data Model**:
    -   Ensure `date` columns are recognized as Date type.
    -   You can merge queries or create a relationship between the two tables on the `date` column if needed, or simply append them if you want a continuous line. Note that `sales_forecast.csv` contains history + future predictions.

## Source Code Details
-   `src/data_preprocessing.py`: Handles data loading, cleaning (filling missing values), and aggregation.
-   `src/feature_engineering.py`: Adds time features and prepares data for Prophet.
-   `src/forecasting_model.py`: key model training and prediction logic using Prophet.
-   `src/export_results.py`: Standardizes output column names for Power BI.
