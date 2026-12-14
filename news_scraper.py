
import requests
from bs4 import BeautifulSoup

# News website
url = "https://www.aljazeera.com/news/"

# Browser headers
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract headlines
    news_list = []

    for heading in soup.find_all("h2"):
        title = heading.get_text(strip=True)

        if title and title not in news_list:
            news_list.append(title)

    # Save headlines
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for number, title in enumerate(news_list, start=1):
            file.write(f"{number}. {title}\n")

    print("News headlines scraped successfully!")
    print("Total headlines:", len(news_list))
    print("Saved in headlines.txt")

except requests.exceptions.RequestException as error:
    print("Error fetching website:", error)

except Exception as error:
    print("Unexpected error:", error)
