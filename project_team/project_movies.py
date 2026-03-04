#import pandas and read data set
import pandas as pd
df = pd.read_csv(r"movie_genre_classification.csv")

# 1. Top 10 highest-rated movies
top10 = df.sort_values(by="Rating", ascending=False).head(10)
print(f'Top 10 highest-rated movies \n {top10[["Title", "Rating"]]}')

# 2. Count of movies per genre
genre_count = df["Genre"].value_counts()
print(f'Count of movies per genre \n {genre_count}')

# 3. Filter movies released before 2000
old_movies = df[df["Year"] < 2000]
print(f'Filter movies released before 2000 \n {old_movies[["Title", "Year"]]}')


# 4. Movies with rating above average
avg_rating = df["Rating"].mean()
movies_above_avg = df[df["Rating"] > avg_rating ]
print(f'Movies with rating above average  \n {movies_above_avg[["Title","Rating"]]} \n ')

# 5. Director with highest average rating
director_avg = (df.groupby("Director")["Rating"].mean())
top_director = director_avg.idxmax()
top_director_avg_rating = director_avg.max()
print(f'Top Director is {top_director} and his ave rate is  {top_director_avg_rating} \n')

#6. Count reviews > 100 characters
count_reviews = (df["Reviews"].str.len() > 100).sum()
print(f'Count Reviews > 100 char is {count_reviews}\n')

#7. Avg rating per year (group by year)
avg_rating_per_year = (df.groupby("Year")["Rating"].mean())
print(f'Avg Rating per Year \n{avg_rating_per_year}')


# 8. Count movies for each individual genre (split multiple genres)
# Split genres and count each genre
df['genres'] = df['Genre'].str.split(',')
genre_counts = df['Genre'].explode().value_counts()
print(genre_counts)

# Bouns:
# 9. Compare average rating of long vs. short movies (>120 mins)
long_movies = df[df['Duration'] > 120]
short_movies = df[df['Duration'] <= 120]
avg_rating_long = long_movies['Rating'].mean()
avg_rating_short = short_movies['Rating'].mean()
print(f"Average rating of long movies: {avg_rating_long}")
print(f"Average rating of short movies: {avg_rating_short}")

# 10. Top-rated movie per genre
top_movies_per_genre = df.groupby('Genre')['Rating'].idxmax()
top_movies = df.loc[top_movies_per_genre]
print(top_movies[['Title', 'Genre', 'Rating']])

