import csv
import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"

def scrape():
    all_quotes = []
    page = 1

    while True:
        response = None
        for attempt in range(3):
            try:
                response = requests.get(f"{BASE_URL}/page/{page}/", timeout=15)
                break
            except requests.RequestException:
                print(f"Page {page}, attempt {attempt + 1} failed. Retrying...")
                time.sleep(2)

        if response is None:
            print(f"Giving up on page {page}.")
            break

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        quotes = soup.find_all("div", class_="quote")
        if not quotes:
            break

        for q in quotes:
            text = q.find("span", class_="text").get_text()
            author = q.find("small", class_="author").get_text()
            tags = ", ".join(t.get_text() for t in q.find_all("a", class_="tag"))
            all_quotes.append([text, author, tags])

        print(f"Page {page} done")
        page += 1

    with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Quote", "Author", "Tags"])
        writer.writerows(all_quotes)

    print(f"Saved {len(all_quotes)} quotes to quotes.csv")

scrape()