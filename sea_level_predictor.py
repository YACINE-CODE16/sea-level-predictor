import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.7, label='Data')

    # Create first line of best fit (all data)
    slope, intercept, r_value, p_value, std_err = linregress(
        df['Year'], df['CSIRO Adjusted Sea Level']
    )

    # Extend line to 2050
    years_extended = np.arange(df['Year'].min(), 2051, 1)
    line_1 = slope * years_extended + intercept
    ax.plot(years_extended, line_1, 'r', label='Best fit line (1880-2014)')

    # Create second line of best fit (from year 2000)
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(
        df_recent['Year'], df_recent['CSIRO Adjusted Sea Level']
    )

    # Extend line from 2000 to 2050
    years_recent = np.arange(2000, 2051, 1)
    line_2 = slope_recent * years_recent + intercept_recent
    ax.plot(years_recent, line_2, 'g', label='Best fit line (2000-2014)')

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()

    # Save plot and return data for testing
    plt.savefig('sea_level_plot.png')
    return ax
