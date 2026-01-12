from src.data_handler import DataHandler

print("="*50)
print("Testing DataHandler")
print("="*50)

# Test 1: Load data
print("\nTest 1: Loading CSV file...")
handler = DataHandler("data/movies.csv")

# Test 2: Search for Nolan movies
print("\nTest 2: Searching for Nolan movies...")
nolan_movies = handler.search_by_column("director", "Nolan")
print(nolan_movies)

# Test 3: Search for movies from 1994
print("\nTest 3: Searching for 1994 movies...")
movies_1994 = handler.search_by_column("year", "1994")
print(movies_1994)

# Test 4: Search for Sci-Fi movies
print("\nTest 4: Searching for Sci-Fi movies...")
scifi_movies = handler.search_by_column("genre", "Sci-Fi")
print(scifi_movies)

print("\n" + "="*50)
print("All tests completed!")
print("="*50)