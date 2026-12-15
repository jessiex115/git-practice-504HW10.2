import csv

with open("data/movies_metadata.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    rows = list(reader)

    print("Number of rows:", len(rows))
    print("Number of columns:", len(columns))
    print("Column names:", columns)

    print("First five movie titles:")
    for row in rows[:5]:
        print(row["title"])
