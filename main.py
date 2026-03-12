from data_loader import load_data
from analyzer import analyze_data

file_path = input("Enter CSV file path: ")

data = load_data(file_path)

if data is not None:
    analyze_data(data)
else:
    print("File not found")