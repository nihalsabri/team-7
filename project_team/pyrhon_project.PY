#import pandas and read data set
import pandas as pd
df = pd.read_csv(r"movie_genre_classification.csv")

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