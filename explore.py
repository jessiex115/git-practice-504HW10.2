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
    # Check missing values
    fields = ["title", "release_date", "original_language",
              "vote_average", "vote_count"]

    print("\nMissing values:")
    for field in fields:
        count = 0
        for row in rows:
            if not row[field]:
                count += 1
        print(field, count)

    # Check duplicate movie IDs
    ids = []
    for row in rows:
        if row["id"]:
            ids.append(row["id"])

    duplicates = len(ids) - len(set(ids))
    print("\nDuplicate movie IDs:", duplicates)
