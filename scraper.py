import csv
import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
OUTPUT_FILE = "prices_report.csv"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def parse_catalog(pages_count: int = 3) -> list[dict]:
    items = []

    for page in range(1, pages_count + 1):
        url = BASE_URL.format(page)
        print(f"Парсинг сторінки {page}: {url}")

        response = requests.get(url, headers=HEADERS, timeout=10)
        response.encoding = "utf-8"

        if response.status_code != 200:
            print(f"Помилка доступу до сторінки {page}: код {response.status_code}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        cards = soup.select("article.product_pod")

        for card in cards:
            title = card.h3.a["title"].strip()
            raw_price = card.select_one("p.price_color").text.strip()
            clean_price = raw_price.replace("£", "").strip()
            availability = card.select_one("p.instock.availability").text.strip()

            items.append({
                "Назва товару": title,
                "Ціна": clean_price,
                "Наявність": availability,
                "Сторінка": page,
            })

        time.sleep(0.5)  # Ввічлива пауза між запитами

    return items


def save_to_csv(data: list[dict], filename: str) -> None:
    if not data:
        print("Дані для збереження відсутні.")
        return

    with open(filename, mode="w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys(), delimiter=";")
        writer.writeheader()
        writer.writerows(data)

    print(f"\nГотово! Зібрано {len(data)} позицій у файл '{filename}'.")


if __name__ == "__main__":
    scraped_data = parse_catalog(pages_count=3)
    save_to_csv(scraped_data, OUTPUT_FILE)