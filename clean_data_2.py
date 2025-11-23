
import csv

def clean_data_2(input_file, output_file):
    with open(input_file, 'r') as infile, open(output_file, 'w', newline='') as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        
        header = next(reader)
        writer.writerow(header)
        
        for row in reader:
            # Replace 0 with empty string
            row = ["" if x == "0" else x for x in row]
            writer.writerow(row)

if __name__ == '__main__':
    clean_data_2('2023-03-09-data.csv', 'cleaned_data.csv')
