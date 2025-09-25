import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

def setup_plot_style():
    """Set up consistent plot styling"""
    plt.style.use('default')
    sns.set_palette("husl")
    plt.rcParams['figure.figsize'] = (12, 8)

def create_regional_comparison_plots(df, save_path):
    """Create regional comparison bar charts"""
    fig, axes = plt.subplots(2, 2, figsize=(20, 15))
    
    # Temperature
    temp_by_region = df.groupby('region')['temp_celsius'].mean().sort_values(ascending=False)
    axes[0,0].bar(temp_by_region.index, temp_by_region.values, color='coral', alpha=0.7)
    axes[0,0].set_title('Average Temperature by Region (°C)', fontsize=14, fontweight='bold')
    
    # Humidity
    humidity_by_region = df.groupby('region')['humidity'].mean().sort_values(ascending=False)
    axes[0,1].bar(humidity_by_region.index, humidity_by_region.values, color='lightblue', alpha=0.7)
    axes[0,1].set_title('Average Humidity by Region (%)', fontsize=14, fontweight='bold')
    
    # Wind speed
    wind_by_region = df.groupby('region')['wind_speed'].mean().sort_values(ascending=False)
    axes[1,0].bar(wind_by_region.index, wind_by_region.values, color='lightgreen', alpha=0.7)
    axes[1,0].set_title('Average Wind Speed by Region (m/s)', fontsize=14, fontweight='bold')
    
    # Cloud cover
    cloud_by_region = df.groupby('region')['cloud'].mean().sort_values(ascending=False)
    axes[1,1].bar(cloud_by_region.index, cloud_by_region.values, color='gray', alpha=0.7)
    axes[1,1].set_title('Average Cloud Cover by Region (%)', fontsize=14, fontweight='bold')
    
    for ax in axes.flat:
        ax.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()

def create_correlation_heatmap(df, columns, save_path):
    """Create correlation heatmap for specified columns"""
    plt.figure(figsize=(12, 10))
    correlation_matrix = df[columns].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, square=True)
    plt.title('Correlation Matrix of Weather Variables', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()

def perform_cluster_analysis(df, features, save_path):
    """Perform K-means clustering analysis"""
    cluster_df = df[features].dropna()
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(cluster_df)
    
    # Elbow method
    wcss = []
    for i in range(1, 11):
        kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
        kmeans.fit(scaled_data)
        wcss.append(kmeans.inertia_)
    
    plt.figure(figsize=(10, 6))
    plt.plot(range(1, 11), wcss, marker='o', linestyle='--')
    plt.title('Elbow Method for Optimal Number of Clusters', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Clusters')
    plt.ylabel('WCSS')
    plt.grid(True)
    plt.savefig(save_path.replace('.png', '_elbow.png'), dpi=300, bbox_inches='tight')
    plt.show()
    
    return scaled_data, wcss