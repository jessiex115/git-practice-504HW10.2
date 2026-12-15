import csv

year_counts = {}

with open("data/movies_cleaned.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        year = row["release_date"][:4]

        if year.isdigit():
            if year not in year_counts:
                year_counts[year] = 0

            year_counts[year] += 1

print("Number of movies released each year:")

for year in sorted(year_counts):
    print(year, year_counts[year])
