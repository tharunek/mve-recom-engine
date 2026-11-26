import csv

def get_integer(value, minimum):
    """Validate an integer greater than or equal to the minimum."""
    try:
        value = int(value)
        if value >= minimum:
            return value
    except ValueError:
        pass
    return None


def get_rating(value):
    """Validate an IMDb rating between 0 and 10."""
    try:
        rating = float(value)
        if 0 <= rating <= 10:
            return rating
    except ValueError:
        pass
    return None


def get_genres(movies):
    """Get one or more comma-separated genres."""
    while True:
        user_input = input(
            "Enter genres separated by commas (e.g. Horror, Mystery): "
        )

        genres = [
            genre.strip().lower()
            for genre in user_input.split(",")
            if genre.strip()
        ]

        all_genres = set()
        for movie in movies:

            movie_genres = [
                    genre.strip().lower()
                    for genre in movie["genres"].split(",")
            ]
            all_genres.update(movie_genres)
            
        if genres:
            if all(genre in all_genres for genre in genres):
                return genres
        
        print("Please enter a valid genre.")


def filter_movies(movies, min_year, genres, min_rating,
                  match_all=True):
    """Return movies matching the user's criteria."""
    matching_movies = []

    for movie in movies:
        try:
            year = int(movie["year"])
            rating = float(movie["averageRating"])
        except (ValueError, TypeError, KeyError):
            continue

        movie_genres = {
            genre.strip().lower()
            for genre in movie["genres"].split(",")
        }

        if year < min_year:
            continue

        if rating < min_rating:
            continue


        if match_all and not all(genre in movie_genres for genre in genres):
            continue

        if not match_all and not any(genre in movie_genres for genre in genres):
            continue


        matching_movies.append(movie)

    return sorted(
        matching_movies,
        key=lambda movie: float(movie["averageRating"]),
        reverse=True
    )


def main():
    """Run the movie recommendation program."""

    try:
        with open("movies.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            movies = list(reader)
    except FileNotFoundError:
        print("Error: movies.csv was not found in this folder.")
        return
    
    print("\n=== Movie Recommendation Engine ===\n")

    while True:
        year = input("Enter a minimum year: ")
        min_year = get_integer(year, 1870)

        if min_year is not None:
            break

        print("Please enter a valid year greater than or equal to 1870.")


    while True:
        rating = input("Enter a minimum IMDb rating (0-10): ")
        min_rating = get_rating(rating)

        if min_rating is not None:
            break

        print("Please enter a valid rating between 0 and 10.")
    
    genres = get_genres(movies)

    while True:
        choice = input(
            "Match all genres or any genre? Enter 'all' or 'any': "
        ).strip().lower()

        if choice in ("all", "any"):
            break

        print("Please enter 'all' or 'any'.")

    results = filter_movies(
        movies,
        min_year,
        genres,
        min_rating,
        match_all=(choice == "all")
    )

    if not results:
        print("\nNo movies matched your criteria.")
        return

    print(f"\nFound {len(results)} matching movie(s). Showing top results:\n")
   
    for movie in results[:10]:
        print(f"Title: {movie['title']}")
        print(f"Year: {movie['year']}")
        print(f"Runtime: {movie['runtimeMinutes']} minutes")
        print(f"Genres: {movie['genres']}")
        print(f"IMDb rating: {movie['averageRating']}")
        print("-" * 35)
            


if __name__ == "__main__":
    main()
