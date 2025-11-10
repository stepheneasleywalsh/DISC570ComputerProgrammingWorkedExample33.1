import csv

with open("database.csv", encoding='utf-8-sig') as f:
    csvRead = csv.reader(f)
    for row in csvRead:
        print(row)  # Print each row in the CSV file