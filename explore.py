import csv

with open("data/movies_metadata.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    count = 0
    for row in reader:
        print(row["title"])
        count += 1

        if count == 5:
            break
