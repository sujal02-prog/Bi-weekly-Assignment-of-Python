#program to ask details of 3 movies (title, director, release year, rating) and store them in a dictionary

movies = {}

for i in range(3):
    print(f"\nEnter details for Movie {i+1}") #entering details
    
    title = input("Title of the Movie: ")
    director = input("Director of the Movie: ")
    year = int(input("Release Year of the Movie: "))
    rating = float(input("Rating (out of 10): "))
    
    movies[title] = {
        "Director": director,
        "Year": year,
        "Rating": rating
    }

print("\nDisplaying the information:") #showing details

for title, details in movies.items():
    print(f"\nTitle: {title}")
    print(f"Director: {details['Director']}")
    print(f"Release Year: {details['Year']}")
    print(f"Rating: {details['Rating']}")

