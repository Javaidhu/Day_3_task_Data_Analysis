
import csv
import matplotlib.pyplot as plt

def perform_eda_2():
    # Create a directory to save the graphs
    import os
    if not os.path.exists('graphs'):
        os.makedirs('graphs')

    with open('cleaned_data.csv', 'r') as infile:
        reader = csv.reader(infile)
        header = next(reader)
        data = {h: [] for h in header}
        for row in reader:
            for h, v in zip(header, row):
                try:
                    data[h].append(float(v))
                except (ValueError, TypeError):
                    data[h].append(None)

    # Time series plot for each pollutant
    for column in header:
        if column not in ['Location', 'DateTime']:
            plt.figure(figsize=(12, 6))
            plt.plot(data[column])
            plt.title(f'Time Series of {column}')
            plt.xlabel('Time')
            plt.ylabel(column)
            plt.savefig(f'graphs/{column}_timeseries.png')
            plt.close()

    print("Exploratory Data Analysis complete. Graphs saved to the 'graphs' directory.")

if __name__ == '__main__':
    perform_eda_2()
