import pandas as pd
import numpy as np
import os

def load_weather_data(file_path):
    """Load Nigeria weather data from CSV file"""
    df = pd.read_csv(file_path)
    return df

def preprocess_data(df):
    """Preprocess the weather data"""
    # Convert temperature from Kelvin to Celsius
    df['temp_celsius'] = df['temp'] - 273.15
    df['temp_min_celsius'] = df['temp_min'] - 273.15
    df['temp_max_celsius'] = df['temp_max'] - 273.15
    
    # Convert datetime columns
    df['sunrise'] = pd.to_datetime(df['sunrise'])
    df['sunset'] = pd.to_datetime(df['sunset'])
    df['daylight_hours'] = (df['sunset'] - df['sunrise']).dt.total_seconds() / 3600
    
    # Create region categories
    df['region'] = df['region'].astype('category')
    
    return df

def check_data_quality(df):
    """Check data quality and missing values"""
    print("=== DATA QUALITY CHECK ===")
    print(f"Dataset shape: {df.shape}")
    
    # Check for missing values
    missing_data = df.isnull().sum()
    missing_percent = (df.isnull().sum() / len(df)) * 100
    missing_info = pd.DataFrame({
        'Missing Count': missing_data,
        'Missing Percentage': missing_percent
    })
    print("Missing values analysis:")
    print(missing_info[missing_info['Missing Count'] > 0])
    
    # Check for duplicates
    print(f"Duplicate rows: {df.duplicated().sum()}")
    
    return missing_info