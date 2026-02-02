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
3.  **Visualizations**:
    
    ### Option A: Standard Line Chart (Interactive) - *Recommended for Reference Look*
    The image you provided is a standard Power BI Line Chart. Here is exactly how to style it to match:

    1.  **Create Visual**: Select the **Line Chart** icon.
    2.  **Data Setup**:
        -   **X-axis**: `date`
        -   **Y-axis**: Add `actual_sales`, `forecasted_sales`, `lower_bound`, `upper_bound`.
    3.  **Formatting** (Paintbrush Icon):
        -   **Lines**:
            -   **Apply Settings to**: Select `actual_sales`.
                -   **Color**: Black (#000000).
                -   **Stroke Width**: 3px.
                -   **Line Style**: Solid.
            -   **Apply Settings to**: Select `forecasted_sales`.
                -   **Color**: Dark Blue (#118DFF).
                -   **Stroke Width**: 3px.
                -   **Line Style**: Solid.
            -   **Apply Settings to**: Select `lower_bound` AND `upper_bound`.
                -   **Color**: Light Blue (#8BC7F7).
                -   **Stroke Width**: 2px.
                -   **Line Style**: Dashed or Dotted.
        -   **Gridlines**:
            -   **Horizontal**: On.
            -   **Style**: Dotted.
            -   **Color**: Light Grey.
        -   **Legend**: Position Top Left.
    
    This will give you the clean, interactive chart with the "envelope" effect for the confidence intervals.

    ### Option B: Python Visual (Exact Replica)
    To get the *exact* Matplotlib plot inside Power BI:
    1.  Click the **Python Visual** icon (PY).
    2.  Drag `date`, `actual_sales`, `forecasted_sales`, `lower_bound`, `upper_bound` into the "Values" well.
    3.  In the code editor that appears at the bottom, paste this:
        ```python
        import matplotlib.pyplot as plt
        import pandas as pd

        # Power BI creates a DataFrame called 'dataset'
        df = dataset.sort_values('date')
        df['date'] = pd.to_datetime(df['date'])

        plt.figure(figsize=(10, 6))
        
        # Plot History (Dots)
        plt.plot(df['date'], df['actual_sales'], 'k.', label='Actual')
        
        # Plot Forecast (Line)
        plt.plot(df['date'], df['forecasted_sales'], 'b-', label='Forecast', linewidth=2)
        
        # Plot Uncertainty Interval (Shaded Area)
        # Filter for rows where we have forecast data
        forecast_data = df.dropna(subset=['forecasted_sales'])
        plt.fill_between(forecast_data['date'], 
                         forecast_data['lower_bound'], 
                         forecast_data['upper_bound'], 
                         color='#0072B2', alpha=0.2)

        plt.title('Sales Forecast')
        plt.xlabel('Date')
        plt.ylabel('Sales')
        plt.tight_layout()
        plt.show()
        ```
    ### Option C: Advanced Python Visual (Stylized)
    Use this script for a more professional, "datascience-style" look with annotations and vibrant colors.
    ```python
    import matplotlib.pyplot as plt
    import pandas as pd
    import matplotlib.dates as mdates

    # 1. Setup Data
    df = dataset.sort_values('date')
    df['date'] = pd.to_datetime(df['date'])

    # 2. Setup Style
    plt.style.use('bmh') # Clean backbone
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Colors
    col_hist = '#333333'   # Dark Grey for history
    col_fcst = '#2E86C1'   # Strong Blue for forecast
    col_fill = '#AED6F1'   # Light Blue for interval

    # 3. Plot History
    ax.plot(df['date'], df['actual_sales'], 'o', 
            color=col_hist, markersize=4, alpha=0.6, label='Historical Sales')

    # 4. Plot Forecast
    # Only plot forecast line where we have predictions
    fcst_data = df.dropna(subset=['forecasted_sales'])
    ax.plot(fcst_data['date'], fcst_data['forecasted_sales'], 
            color=col_fcst, linewidth=3, label='Forecast')

    # 5. Add Confidence Interval
    ax.fill_between(fcst_data['date'], 
                    fcst_data['lower_bound'], 
                    fcst_data['upper_bound'], 
                    color=col_fcst, alpha=0.2)
                    
    # 6. Highlights & Annotations
    # Mark the separation between history and forecast (last actual date)
    last_actual = df.dropna(subset=['actual_sales'])['date'].max()
    ax.axvline(last_actual, color='red', linestyle='--', alpha=0.5)
    ax.text(last_actual, df['actual_sales'].max() * 0.95, ' Forecast Start ', 
            color='red', ha='right', va='top', fontsize=10, backgroundcolor='white')

    # 7. Formatting
    ax.set_title('Sales Forecast & Uncertainty', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Total Sales', fontsize=12)
    ax.legend(loc='upper left', frameon=True, facecolor='white', framealpha=1)
    
    # Format Date Axis
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%b'))
    ax.grid(True, linestyle=':', alpha=0.6)
    
    plt.tight_layout()
    plt.show()
    ```
    *Ensure you have dragged `date`, `actual_sales`, `forecasted_sales`, `lower_bound`, `upper_bound` into the generated dataframe.*

## Source Code Details
-   `src/data_preprocessing.py`: Handles data loading, cleaning (filling missing values), and aggregation.
-   `src/feature_engineering.py`: Adds time features and prepares data for Prophet.
-   `src/forecasting_model.py`: key model training and prediction logic using Prophet.
-   `src/export_results.py`: Standardizes output column names for Power BI.
