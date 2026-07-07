
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('imdb_top_1000_sample.csv')
df.columns = df.columns.str.strip()  # Clean column names


print("First 5 rows:")
print(df.head())
print("\nData Info:")
print(df.info())
print("\nUnique genres:", df['Genre'].nunique())
print("Unique directors:", df['Director'].nunique())


print("\nMissing values per column:")
print(df.isnull().sum())

df.dropna(subset=['Released_Year'], inplace=True)

top_movies = df.sort_values(by='IMDB_Rating', ascending=False).head(10)
print("\nTop 10 Movies by Rating:")
print(top_movies[['Series_Title', 'IMDB_Rating', 'Released_Year']])


director_counts = df['Director'].value_counts()
top_directors = df[df['Director'].isin(director_counts[director_counts >= 3].index)]
avg_ratings = top_directors.groupby('Director')['IMDB_Rating'].mean().sort_values(ascending=False).head(5)
print("\nTop 5 Directors by Avg Rating (min 3 movies):")
print(avg_ratings)


df['Genre'] = df['Genre'].str.split(', ')
df_exploded = df.explode('Genre')
genre_counts = df_exploded['Genre'].value_counts().head(5)
print("\nTop 5 Most Common Genres:")
print(genre_counts)


year_counts = df['Released_Year'].value_counts().sort_index()
print("\nMovies Released Per Year:")
print(year_counts)



