import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_all = range(df["Year"].min(), 2051)
    plt.plot(x_all, res_all.intercept + res_all.slope * pd.Series(x_all), "r")

    # Create second line of best fit
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(
        df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"]
    )
    x_recent = range(2000, 2051)
    plt.plot(
        x_recent, res_recent.intercept + res_recent.slope * pd.Series(x_recent), "g"
    )

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig("sea_level_plot.png")
    return plt.gca()