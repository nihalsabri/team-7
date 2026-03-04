import pandas as pd
import fire

df = pd.read_csv(r"movie_genre_classification.csv")

class MovieCLI:
    def __init__(self, df):
        self.df = df

    def top_10(self):
        # 1. Top 10 highest-rated movies
        top10 = self.df.sort_values(by="Rating", ascending=False).head(10)
        print(f'Top 10 highest-rated movies \n {top10[["Title", "Rating"]]}')

    def count_genres(self):
        # 2. Count of movies per genre
        genre_count = self.df["Genre"].value_counts()
        print(f'Count of movies per genre \n {genre_count}')

    def old_movies(self, year=2000):
        #3. Filter movies released before a specific year (default 2000)
        old_movies = self.df[self.df["Year"] < year]
        print(f'Filter movies released before {year} \n {old_movies[["Title", "Year"]]}')

    def above_average(self):
        # 4. Movies with rating above average
        avg_rating = self.df["Rating"].mean()
        movies_above_avg = self.df[self.df["Rating"] > avg_rating]
        print(f'Movies with rating above average ({avg_rating:.2f}) \n {movies_above_avg[["Title","Rating"]]} \n ')

    def top_director(self):
        # 5. Director with highest average rating
        director_avg = (self.df.groupby("Director")["Rating"].mean())
        top_director = director_avg.idxmax()
        top_director_avg_rating = director_avg.max()
        print(f'Top Director is {top_director} and his ave rate is  {top_director_avg_rating} \n')

    def long_reviews(self):
        # 6. Count reviews > 100 characters
        count_reviews = (self.df["Reviews"].str.len() > 100).sum()
        print(f'Count Reviews > 100 char is {count_reviews}\n')

    def avg_per_year(self):
        # 7. Avg rating per year (group by year)
        avg_rating_per_year = (self.df.groupby("Year")["Rating"].mean())
        print(f'Avg Rating per Year \n{avg_rating_per_year}')

    def split_genres(self):
        # 8. Count movies for each individual genre (split multiple genres)
        genre_counts = self.df['Genre'].str.split(',').explode().value_counts()
        print(genre_counts)

    def compare_duration(self):
        #9. Compare average rating of long vs. short movies (>120 mins)
        long_movies = self.df[self.df['Duration'] > 120]
        short_movies = self.df[self.df['Duration'] <= 120]
        avg_rating_long = long_movies['Rating'].mean()
        avg_rating_short = short_movies['Rating'].mean()
        print(f"Average rating of long movies: {avg_rating_long}")
        print(f"Average rating of short movies: {avg_rating_short}")

    def top_per_genre(self):
        # 10. Top-rated movie per genre
        top_movies_per_genre = self.df.groupby('Genre')['Rating'].idxmax()
        top_movies = self.df.loc[top_movies_per_genre]
        print(top_movies[['Title', 'Genre', 'Rating']])

    def all(self):
        
        self.top_10()
        self.count_genres()
        self.old_movies()
        self.above_average()
        self.top_director()
        self.long_reviews()
        self.avg_per_year()
        self.split_genres()
        self.compare_duration()
        self.top_per_genre()

if __name__ == "__main__":
    fire.Fire(MovieCLI(df))