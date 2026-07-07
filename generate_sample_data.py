import pandas as pd

# Create a sample of IMDb Top 1000 movies-like dataset
data = {
    "Series_Title": [
        "The Shawshank Redemption", "The Godfather", "The Dark Knight", "Pulp Fiction", "Forrest Gump",
        "Inception", "Fight Club", "The Matrix", "Goodfellas", "Se7en"
    ],
    "Released_Year": [1994, 1972, 2008, 1994, 1994, 2010, 1999, 1999, 1990, 1995],
    "Certificate": ["A", "A", "U/A", "A", "U", "U/A", "A", "A", "A", "A"],
    "Runtime": ["142 min", "175 min", "152 min", "154 min", "142 min", "148 min", "139 min", "136 min", "146 min", "127 min"],
    "Genre": [
        "Drama", "Crime, Drama", "Action, Crime, Drama", "Crime, Drama", "Drama, Romance",
        "Action, Adventure, Sci-Fi", "Drama", "Action, Sci-Fi", "Biography, Crime, Drama", "Crime, Drama, Mystery"
    ],
    "IMDB_Rating": [9.3, 9.2, 9.0, 8.9, 8.8, 8.7, 8.8, 8.7, 8.7, 8.6],
    "Director": [
        "Frank Darabont", "Francis Ford Coppola", "Christopher Nolan", "Quentin Tarantino", "Robert Zemeckis",
        "Christopher Nolan", "David Fincher", "Lana Wachowski", "Martin Scorsese", "David Fincher"
    ],
    "Meta_score": [80, 100, 84, 94, 82, 74, 66, 73, 90, 65]
}

# Create a DataFrame
df_sample = pd.DataFrame(data)

# Save the dataset to a CSV file
csv_path = "imdb_top_1000_sample.csv"
df_sample.to_csv(csv_path, index=False)


