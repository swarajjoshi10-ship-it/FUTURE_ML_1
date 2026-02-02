import pandas as pd

def create_features(df):
    """
    Create time-based features (month, year) for analysis/plotting purposes.
    Note: Prophet handles seasonality internally, but these are good for EDA.
    """
    df = df.copy()
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    return df

def prepare_prophet_data(df):
    """
    Rename columns to 'ds' and 'y' required by Prophet.
    """
    # Prophet requires columns 'ds' (date type) and 'y' (target)
    prophet_df = df.rename(columns={'date': 'ds', 'sales': 'y'})
    return prophet_df
