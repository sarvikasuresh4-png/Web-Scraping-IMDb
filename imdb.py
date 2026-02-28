import requests
from bs4 import BeautifulSoup
import pandas as pd
url = "https://www.imdb.com/chart/top/"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
movies = soup.find_all("li", class_="ipc-metadata-list-summary-item")
movie_data = []
for movie in movies:
    title = movie.h3.text
    rating = movie.find("span", class_="ipc-rating-star").text
    movie_data.append([title, rating])
df = pd.DataFrame(movie_data, columns=["Title", "Rating"])
df.to_csv("imdb_movies_full.csv", index=False)
print("Web Scraping Completed Successfully!")
