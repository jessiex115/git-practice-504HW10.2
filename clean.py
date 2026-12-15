import csv

fields = ["id", "title", "release_date",
          "original_language", "vote_average", "vote_count"]

cleaned_rows = []
ids = set()

with open("data/movies_metadata.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if not all(row[field] for field in fields):
            continue

        if row["id"] in ids:
            continue

        ids.add(row["id"])

        cleaned_row = {}
        for field in fields:
            cleaned_row[field] = row[field]

        cleaned_rows.append(cleaned_row)

with open("data/movies_cleaned.csv", "w",
          encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(cleaned_rows)

print("Number of cleaned records:", len(cleaned_rows))
