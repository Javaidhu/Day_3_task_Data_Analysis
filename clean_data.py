
import pandas as pd

def clean_data(file_path):
    # Load the dataset
    df = pd.read_csv(file_path)

    # Rename the columns
    df.columns = ['Location', 'Date', 'Time', 'NoX', 'SoX', 'CO', 'O3', 'pm2.5', 'pm10', 'temp', 'humidity']

    # Convert 'Date' and 'Time' to datetime
    df['Date'] = pd.to_datetime(df['Date'])
    df['Time'] = pd.to_timedelta(df['Time'], unit='h')
    df['DateTime'] = df['Date'] + df['Time']

    # Drop the original 'Date' and 'Time' columns
    df = df.drop(['Date', 'Time'], axis=1)

    # Set 'DateTime' as the index
    df = df.set_index('DateTime')

    # Replace 0 values with NaN
    df = df.replace(0, pd.NA)

    # Drop rows with all NaN values
    df = df.dropna(how='all')

    # Drop duplicate rows
    df = df.drop_duplicates()

    # Save the cleaned data to a new CSV file
    df.to_csv('cleaned_data.csv')

    print("Data cleaning complete. Cleaned data saved to 'cleaned_data.csv'")

if __name__ == '__main__':
    clean_data('2023-03-09-data.csv')
