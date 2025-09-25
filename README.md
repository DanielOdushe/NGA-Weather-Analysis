#  Spatio-Temporal Analysis of Weather Patterns in Nigeria on 2/21/2024

##  Project Overview
This project analyzes weather patterns across Nigeria and builds machine learning models to predict temperature based on various meteorological and geographical features. The analysis covers 6 regions, 144 cities, and 22,541 data points, providing comprehensive insights into Nigeria's climate patterns.

##  Dataset Characteristics
- **Total Records**: 22,541 weather observations
- **Geographical Coverage**: 6 regions (Anambra, Borno, Kaduna, Kogi, Lagos, Rivers)
- **Features Analyzed**: Temperature, humidity, pressure, wind speed, cloud cover, population, and geographical coordinates
- **Temperature Range**: 17.9°C to 41.0°C (Mean: 30.2°C)

##  Key Insights

### Regional Weather Patterns
- **Hottest Region**: Anambra (mean temp: 31.58°C)
- **Coolest Region**: Kaduna (mean temp: 27.33°C)
- **Most Humid**: Lagos (67.0% humidity)
- **Driest**: Borno (21.89% humidity)
- **Highest Pressure**: Kaduna (1011.91 hPa)
- **Windiest**: Borno (3.94 m/s average wind speed)

### Feature Correlations with Temperature
- **Strong Negative Correlation**: Pressure (-0.640)
- **Moderate Negative Correlation**: Humidity (-0.296)
- **Positive Correlation**: Wind Speed (0.221)

### Feature Importance (Random Forest)
1. **Pressure** (48.28%) - Most significant predictor
2. **Humidity** (25.21%)
3. **Latitude** (6.67%)
4. **Wind Speed** (6.50%)
5. **Cloud Cover** (5.75%)

##  Machine Learning Models Performance

### Model Comparison
| Model 			| MSE 	| RMSE | MAE 	| R²	 | Cross-Validated R² |
|-------|-----|------|-----|----|-----------------------|
| Random Forest 		| 0.202 | 0.449 | 0.223 | 0.987 | 0.986 |
| Gradient Boosting 		| 1.681 | 1.297 | 0.957 | 0.893 | 0.891 |
| Support Vector Regression 	| 1.839 | 1.356 | 0.903 | 0.883 | 0.884 |
| Linear Regression 		| 6.018 | 2.453 | 2.005 | 0.617 | 0.634 |
| Ridge Regression		| 6.018 | 2.453 | 2.005 | 0.617 | 0.634 |
| Lasso Regression 		| 6.154 | 2.481 | 2.012 | 0.608 | 0.623 |





##  Clustering Analysis
The data was grouped into 9 distinct clusters revealing different weather patterns:

- **Cluster 0**: Very hot (35.72°C) with moderate humidity
- **Cluster 1**: High wind speed (4.91 m/s) with high cloud cover
- **Cluster 6**: Coolest (23.17°C) with high cloud coverage
- **Cluster 8**: Hottest (36.72°C) and driest (8.62% humidity)

##  Weather Conditions by Region
- **Borno**: Predominantly cloudy (6,430 instances) with no rain recorded
- **Lagos**: Highest rainfall frequency (426 rain instances)
- **Anambra**: Balanced distribution of clear, cloudy, and rainy conditions

##  Best Performing Model
**Random Forest Regressor** demonstrated exceptional performance:
- **R² Score**: 0.987 (98.7% variance explained)
- **MAE**: Only 0.223°C error on average
- **Robustness**: High cross-validated R² (0.986) with low standard deviation

## Conclusion

This project successfully demonstrates that temperature in Nigeria can be predicted with high accuracy using meteorological and geographical features. The Random Forest model outperformed all other algorithms, achieving near-perfect prediction accuracy (98.7% R² score).

### Key Findings:
1. **Pressure is the strongest predictor** of temperature in Nigeria, explaining nearly 50% of the variance
2. **Regional variations** significantly impact weather patterns, with northern regions (Borno, Kaduna) showing different characteristics from southern regions (Lagos, Rivers)
3. **Tree-based models** (Random Forest, Gradient Boosting) significantly outperform linear models for this prediction task
4. **Weather patterns cluster** into distinct groups that transcend regional boundaries, suggesting microclimates within the country

### Practical Applications:
- Accurate temperature forecasting for agricultural planning
- Energy demand prediction for utility companies
- Climate change impact assessment
- Urban planning and infrastructure development

The models developed can serve as a foundation for building real-time weather prediction systems tailored to Nigeria's unique climatic conditions.

---

##  Project Files Output files
- `model_performance_results.csv` - Detailed model performance metrics
- `cluster_analysis_summary.csv` - Weather pattern clustering results
- `weather_data_summary.csv` - Overall dataset statistics
- `weather_conditions_by_region.csv` - Regional weather condition counts
- `regional_summary_statistics.csv` - Detailed regional statistics
- `modeling_summary_simple.csv` - Modeling overview and feature correlations
- `modeling_summary_table.csv` - Comprehensive modeling statistics

##  Technologies Used
- Python
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn etc.
- Jupyter Notebook

---

*This analysis provides valuable insights for meteorologists, agricultural planners, and policymakers working in West African climate contexts.*