import csv
import pytest
from project import filter_movies, get_rating, get_integer


with open("movies.csv", "r", newline="", encoding="utf-8") as file:
    movies = list(csv.DictReader(file))


def test_minimum_year():
    results = filter_movies(movies, 2000, ["drama"], 0)
    for movie in results:
        assert int(movie["year"]) >= 2000


def test_genres():
    results = filter_movies(movies, 2000, ["drama", "comedy"], 0)
    for movie in results:
        genres = movie["genres"].lower().split(",")
        assert "drama" in genres
        assert "comedy" in genres


def test_invalid_year():
    bad_movie = {
        "year": "unknown",
        "averageRating": "8.0",
        "genres": "Drama"
    }
    assert filter_movies([bad_movie], 2000, ["drama"], 0) == []


def test_missing_genres():
    bad_movie = {"year": "2010", "averageRating": "8.0"}
    with pytest.raises(KeyError):
        filter_movies([bad_movie], 2000, ["drama"], 0)


def test_get_integer():
    assert get_integer("2010", 1870) == 2010
    assert get_integer("1800", 1870) is None
    assert get_integer("abc", 1870) is None


def test_get_rating():
    assert get_rating("6.5") == 6.5
    assert get_rating("11") is None
    assert get_rating("invalid") is None
