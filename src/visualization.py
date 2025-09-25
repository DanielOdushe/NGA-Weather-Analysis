"""src/visualization.py

Plotting helpers for time-series, EDA, and basic geospatial maps.
For interactive maps, consider building functions that return folium.Map objects.
"""
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


def plot_time_series(df: pd.DataFrame, x: str, y: str, title: str=None, out_path: str=None):
    ax = df.plot(x=x, y=y, figsize=(10,4))
    if title:
        ax.set_title(title)
    if out_path:
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        ax.figure.savefig(out_path, bbox_inches='tight')
    return ax


def save_figure(fig, out_path: str):
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches='tight')
