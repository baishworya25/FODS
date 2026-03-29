movies = {}

for i in range(1, 4):
    title = input(f"Enter Movie {i} Title: ")
    director = input("Director: ")
    year = input("Release year: ")
    rating = input("Rating: ")
    movies[title] = {"Director": director, "Year": year, "Rating": rating}

print("\n-- Movie Collection --")
for title, info in movies.items():
    print(f"Title: {title} | Director: {info['Director']} | Year: {info['Year']} | Rating: {info['Rating']}")