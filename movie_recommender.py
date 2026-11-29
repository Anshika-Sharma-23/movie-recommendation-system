"""Movie Recommendation System - rule-based scoring (2026CSAE100)."""
import csv

# Scoring weights (the transparent rule used for ranking)
GENRE_POINTS, LANGUAGE_POINTS, RATING_POINTS, YEAR_POINTS = 40, 30, 15, 5


class Movie:
    """One movie record read from movies.csv."""

    def __init__(self, title, year, genre, language, rating, theme):
        self.title = title
        self.year = year
        self.genre = genre
        self.language = language
        self.rating = rating
        self.theme = theme

    def score(self, genre, language, min_rating, min_year):
        """Rule-based match score (higher = better match)."""
        total = self.rating                      # small quality component
        if self.genre.lower() == genre.lower():
            total += GENRE_POINTS
        if self.language.lower() == language.lower():
            total += LANGUAGE_POINTS
        if self.rating >= min_rating:
            total += RATING_POINTS
        if self.year >= min_year:
            total += YEAR_POINTS
        return total

    def line(self):
        return f"{self.title} | {self.year} | {self.genre} | {self.language} | Rating: {self.rating}"


def load_movies(filename="movies.csv"):
    """F1: read movies.csv into a list of Movie objects."""
    movies = []
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                movies.append(Movie(row["title"], int(row["year"]), row["genre"],
                                    row["language"], float(row["rating"]), row["theme"]))
    except FileNotFoundError:
        print("Error: movies.csv not found.")
    except (ValueError, KeyError):
        print("Error: movies.csv has a bad row.")
    return movies


def read_number(prompt, low, high, kind=float):
    """F2: keep asking until a number in [low, high] is entered."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Input cannot be empty.")
            continue
        try:
            value = kind(text)
        except ValueError:
            print("Invalid input. Please type a number.")
            continue
        if value < low or value > high:
            print(f"Please enter a value between {low} and {high}.")
        else:
            return value


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Input cannot be empty.")


def recommend(movies, genre, language, min_rating, min_year):
    """F3: filter by rating/year, score, sort, return top 5."""
    matches = [m for m in movies if m.rating >= min_rating and m.year >= min_year]
    ranked = sorted(matches, key=lambda m: (m.score(genre, language, min_rating, min_year), m.rating),
                    reverse=True)
    return ranked[:5]


def get_recommendations(movies):
    genre = read_text("Preferred genre: ")
    language = read_text("Preferred language: ")
    min_rating = read_number("Minimum rating (0-10, e.g. 7.5): ", 0, 10)
    min_year = read_number("Minimum release year (1900-2026): ", 1900, 2026, int)
    top = recommend(movies, genre, language, min_rating, min_year)
    print("\n===== RECOMMENDED MOVIES =====")
    if not top:
        print("No movie matches your requirements.")
    for i, m in enumerate(top, 1):
        print(f"{i}. {m.line()}")
        print(f"   Why: {m.theme}")
        print(f"   Match Score: {m.score(genre, language, min_rating, min_year):.2f}")
    print("==============================")


def search_movie(movies):
    """F4: keyword search on titles."""
    key = read_text("Enter title : ").lower()
    found = [m for m in movies if key in m.title.lower()]
    if not found:
        print("No movie found.")
    for m in found:
        print(m.line())


def show_genres(movies):
    for g in sorted({m.genre for m in movies}):       # set -> unique genres
        print("-", g)


def main():
    movies = load_movies()
    if not movies:
        return
    while True:
        print("\n====== MOVIE RECOMMENDATION SYSTEM ======")
        print("1. Get movie recommendations\n2. Search a movie\n3. View available genres\n4. Exit\n5. About")
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            get_recommendations(movies)
        elif choice == "2":
            search_movie(movies)
        elif choice == "3":
            show_genres(movies)
        elif choice == "4":
            print("Thank you for using the system.")
            break
        elif choice == "5":
            print("Movie Recommendation System - Python project, 2026CSAE100.")
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    main()
