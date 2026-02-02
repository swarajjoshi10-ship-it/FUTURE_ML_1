import pandas as pd
import os

def load_data(filepath):
    """
    Load raw sales data from CSV.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    # Try reading with utf-8, fallback to cp1252/latin1 if needed
    try:
        df = pd.read_csv(filepath, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(filepath, encoding='cp1252')
    return df

def clean_data(df):
    """
    Clean the data: handle missing values, convert dates.
    Adapting for Superstore dataset.
    """
    # Rename columns if using Superstore data
    if 'Order Date' in df.columns:
        df = df.rename(columns={'Order Date': 'date', 'Sales': 'sales'})
        
    # Convert date to datetime
    # Superstore date format is roughly MM/DD/YYYY
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    
    # Fill missing sales with 0 (assuming no sales recorded means 0 sales)
    df['sales'] = df['sales'].fillna(0)
    
    # Ensure sales are non-negative
    df['sales'] = df['sales'].clip(lower=0)
    
    return df

def aggregate_data(df):
    """
    Aggregate daily sales to monthly frequency.
    """
    # Resample to monthly start 'MS'
    monthly_sales = df.set_index('date').resample('MS')['sales'].sum().reset_index()
    return monthly_sales
