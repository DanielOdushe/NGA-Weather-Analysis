import pandas as pd
import numpy as np
import os

def create_output_directories(base_path, folder_names):
    """Create output directories for analysis results"""
    folders = {}
    for folder_name in folder_names:
        folder_path = os.path.join(base_path, folder_name)
        os.makedirs(folder_path, exist_ok=True)
        folders[folder_name] = folder_path
        print(f"Created directory: {folder_path}")
    return folders

def save_summary_statistics(df, group_col, numeric_cols, save_path):
    """Generate and save summary statistics"""
    summary = df.groupby(group_col)[numeric_cols].agg(['mean', 'std', 'min', 'max', 'count']).round(2)
    summary.to_csv(save_path)
    return summary

def regional_weather_conditions(df, save_path):
    """Analyze and save weather conditions by region"""
    weather_by_region = df.groupby(['region', 'description']).size().unstack(fill_value=0)
    weather_by_region.to_csv(save_path)
    return weather_by_region

def format_temperature_kelvin_to_celsius(df, temp_columns):
    """Convert temperature columns from Kelvin to Celsius"""
    for col in temp_columns:
        if col in df.columns:
            df[f'{col}_celsius'] = df[col] - 273.15
    return df

def calculate_daylight_hours(df):
    """Calculate daylight hours from sunrise and sunset"""
    df['sunrise'] = pd.to_datetime(df['sunrise'])
    df['sunset'] = pd.to_datetime(df['sunset'])
    df['daylight_hours'] = (df['sunset'] - df['sunrise']).dt.total_seconds() / 3600
    return df