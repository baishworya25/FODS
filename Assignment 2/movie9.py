'''
This script allows a user to input data for three movies.
It stores the information in a nested dictionary structure,
using the movie title as the primary key.
'''
# Initialize an empty dictionary to store the collection
movies = {}

# Loop exactly 3 times to gather movie data
for i in range(1, 4):
    title = input(f"Enter Movie {i} Title: ")
    director = input("Director: ")
    year = input("Release year: ")
    rating = input("Rating: ")

    # Store data in a nested dictionary format
    # The title acts as the key and its value is another dictionary of details
    movies[title] = {"Director": director, "Year": year, "Rating": rating}

# Display the formatted collection
print("\n-- Movie Collection --")

#Use .item() to iternate through both the 'key' (title) and the 'value' (info dictionary)
for title, info in movies.items():
    print(f"Title: {title} | Director: {info['Director']} | Year: {info['Year']} | Rating: {info['Rating']}")