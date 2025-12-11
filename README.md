# Sea Level Predictor

This project analyzes a dataset of global average sea level change since 1880 and predicts sea level change through year 2050.

## Project Description

The project uses historical sea level data from the US Environmental Protection Agency to:
- Create a scatter plot of sea level changes from 1880 to 2014
- Calculate and plot a line of best fit using all available data
- Calculate and plot a second line of best fit using only data from year 2000 onwards
- Predict sea level rise through 2050 using both regression models

## Features

- Data analysis using Pandas
- Data visualization using Matplotlib
- Linear regression using SciPy
- Prediction modeling for future sea level changes

## Installation

1. Clone the repository
2. Install required dependencies:
```bash
pip install pandas matplotlib scipy numpy
```

## Usage

Run the main script to generate the sea level prediction plot:
```bash
python main.py
```

This will:
- Generate a scatter plot with historical data
- Display two lines of best fit
- Save the plot as `sea_level_plot.png`
- Run unit tests to verify the implementation

## Files

- `sea_level_predictor.py` - Main prediction and plotting functions
- `main.py` - Entry point for running the analysis
- `test_module.py` - Unit tests for verification
- `epa-sea-level.csv` - Historical sea level data

## Data Source

Global Average Absolute Sea Level Change, 1880-2014 from the US Environmental Protection Agency using data from CSIRO, 2015; NOAA, 2015.

## License

This project is open source and available for educational purposes.
