import gzip
import csv

with gzip.open("title.ratings.tsv.gz", "rt", encoding="utf-8") as f:
    ratings_reader = csv.DictReader(f, delimiter="\t")
    ratings = {
        row["tconst"]: row
        for row in ratings_reader
        if row["numVotes"].isdigit() and int(row["numVotes"]) >= 5000
    }

with gzip.open("title.basics.tsv.gz", "rt", encoding="utf-8") as f, \
     open("movies.csv", "w", newline="", encoding="utf-8") as movies:

    basics_reader = csv.DictReader(f, delimiter="\t")

    fieldnames = [
        "tconst",
        "title",
        "year",
        "runtimeMinutes",
        "genres",
        "averageRating"
    ]

    writer = csv.DictWriter(movies, fieldnames=fieldnames)
    writer.writeheader()

    for row in basics_reader:
        if row["titleType"] != "movie":
            continue

        if not row["startYear"].isdigit() or int(row["startYear"]) < 1960:
            continue

        if row["runtimeMinutes"] == r"\N" or row["genres"] == r"\N":
            continue

        rating = ratings.get(row["tconst"])

        if rating is None:
            continue

        writer.writerow({
            "tconst": row["tconst"],
            "title": row["primaryTitle"],
            "year": row["startYear"],
            "runtimeMinutes": row["runtimeMinutes"],
            "genres": row["genres"],
            "averageRating": rating["averageRating"]
        })

print("Movie catalogue created successfully.")

