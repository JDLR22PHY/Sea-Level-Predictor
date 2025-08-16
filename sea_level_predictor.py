import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(15, 5))
    x = df["Year"]
    y = df['CSIRO Adjusted Sea Level']
    plt.scatter(x, y,)


    # Create first line of best fit
    res = linregress(x, y)
    start_year = df["Year"].min()
    end_year = 2050
    data_fit = {"Year": [], "sea_level": []
            }

    data_fit["Year"] = [year for year in range(start_year, end_year + 1)]
    data_fit["sea_level"] = [res.slope * year + res.intercept for year in range(start_year , end_year + 1)]

    plt.plot(data_fit["Year"], data_fit["sea_level"], "r")


    # Create second line of best fit
    df = df.loc[df['Year'] >= 2000]
    x_2 = df["Year"]
    y_2 = df['CSIRO Adjusted Sea Level']
    res_2 = linregress(x_2, y_2)
    start_year, end_year = 2000, 2050
    data_fit["Year"] = [year for year in range(start_year, end_year + 1)]
    data_fit["sea_level"] = [res_2.slope * year + res_2.intercept for year in range(start_year , end_year + 1)]

    plt.plot(data_fit["Year"], data_fit["sea_level"], "g")




    # Add labels and title
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()