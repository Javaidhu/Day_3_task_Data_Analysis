# Data Analysis Project

This project performs data analysis on air quality data from a CSV file.

## Files

- `2023-03-09-data.csv`: The raw data file.
- `clean_data.py`: A Python script to clean the raw data.
- `clean_data_2.py`: An alternative Python script to clean the raw data without using pandas.
- `EDA.py`: A Python script for exploratory data analysis and visualization.
- `EDA_2.py`: An alternative Python script for exploratory data analysis without using pandas.
- `cleaned_data.csv`: The cleaned data file.
- `graphs/`: A directory containing the generated graphs.
- `dashboard.html`: An HTML file to display the cleaned data and graphs.
- `requirements.txt`: A file listing the required Python libraries.

## How to Run

1. **Install the required libraries:**
   ```
   pip install -r requirements.txt
   ```

2. **Run the data cleaning script:**
   ```
   python clean_data_2.py
   ```

3. **Run the exploratory data analysis script:**
   ```
   python EDA_2.py
   ```

4. **Open the dashboard:**
   Open the `dashboard.html` file in your web browser to view the cleaned data and the generated graphs.

## Notes

- The `clean_data.py` and `EDA.py` scripts might fail due to issues with the pandas library installation. In that case, use the alternative scripts `clean_data_2.py` and `EDA_2.py`.
- The alternative scripts provide a subset of the analysis and visualizations. For a full analysis, a working installation of pandas is required.
