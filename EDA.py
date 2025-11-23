
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda():
    # Load the cleaned dataset
    df = pd.read_csv('cleaned_data.csv', index_col='DateTime', parse_dates=True)

    # Create a directory to save the graphs
    import os
    if not os.path.exists('graphs'):
        os.makedirs('graphs')

    # Time series plot for each pollutant
    for column in df.columns:
        if column != 'Location':
            plt.figure(figsize=(12, 6))
            df[column].plot()
            plt.title(f'Time Series of {column}')
            plt.xlabel('DateTime')
            plt.ylabel(column)
            plt.savefig(f'graphs/{column}_timeseries.png')
            plt.close()

    # Correlation heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
    plt.title('Correlation Heatmap')
    plt.savefig('graphs/correlation_heatmap.png')
    plt.close()

    # Boxplots for each pollutant
    plt.figure(figsize=(12, 6))
    df.drop('Location', axis=1).boxplot()
    plt.title('Distribution of Pollutants')
    plt.xticks(rotation=45)
    plt.savefig('graphs/pollutants_boxplot.png')
    plt.close()

    print("Exploratory Data Analysis complete. Graphs saved to the 'graphs' directory.")

if __name__ == '__main__':
    perform_eda()
