# Beijing PM2.5 Prediction

This project predicts hourly PM2.5 air pollution in Beijing from weather variables. Phase 2 prepares the data, trains a linear regression baseline, compares it with Ridge and Lasso using time-series cross-validation, and includes a script that simulates a live sensor

### Dataset
- Hourly readings from 1 Jan 2010 to 31 Dec 2014
- It has 43,824 observations and 13 variables
- Target variable: PM2.5
- Six features that were chosen: dewpoint, temperature, pressure, cumulated wind speed, cumulated hours of snow and cumulated hours of rain
- The combined wind direction (cbwd) is categorical and was not used in the baseline

### What the notebook does 
1. Preprocessing - combines year, month, day and hour into a datetime index, checks for duplicates, forward fills missing PM2.5 values.
2. Exploratory Plots - summary statistics, histograms, boxplots, correlation heatmap and scatter plots.
3. Modelling - a chronological 80/20 split with no random shuffling, training a baseline model, comapring the baseline model with Ridge and Lasso.

### How to run

Install the requirements:

```pip install pandas numpy matplotlib seaborn scikit-learn jupyter```

Notebook: open beijing.ipynb in Jupyter or VS Code and run all cells (the CSV must be in the same folder).

Stream script:

```python script.py```

It prints one hourly reading every 0.5 seconds to simulate a live sensor. Stop it with Ctrl+C, since the full file would take several hours.