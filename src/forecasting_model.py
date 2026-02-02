from prophet import Prophet
import pandas as pd

def train_model(df):
    """
    Train a Prophet model on the provided data.
    Input df must have columns 'ds' and 'y'.
    """
    model = Prophet(yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
    model.fit(df)
    return model

def generate_forecast(model, periods=12):
    """
    Generate forecast for the next 'periods' months.
    """
    # Create future dataframe
    future = model.make_future_dataframe(periods=periods, freq='MS')
    
    # Predict
    forecast = model.predict(future)
    
    return forecast
