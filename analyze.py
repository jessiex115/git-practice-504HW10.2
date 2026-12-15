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

# Analyze movie languages
language_counts = {}

with open("data/movies_cleaned.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        language = row["original_language"]

        if language not in language_counts:
            language_counts[language] = 0

        language_counts[language] += 1

print("\nTop 10 movie languages:")

top_languages = sorted(language_counts.items(),
                       key=lambda item: item[1],
                       reverse=True)

for language, count in top_languages[:10]:
    print(language, count)

# Analyze movie ratings
ratings = []

with open("data/movies_cleaned.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            rating = float(row["vote_average"])
            vote_count = float(row["vote_count"])

            if 0 <= rating <= 10 and vote_count > 0:
                ratings.append(rating)

        except ValueError:
            continue

if ratings:
    print("\nMovie rating analysis:")
    print("Average rating:", round(sum(ratings) / len(ratings), 2))
    print("Highest rating:", max(ratings))
    print("Lowest rating:", min(ratings))

    high_rated = 0

    for rating in ratings:
        if rating >= 8:
            high_rated += 1

    print("Number of movies rated 8 or above:", high_rated)
