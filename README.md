# Python Catalog Price Scraper

Автоматичний парсер товарних каталогів на Python для моніторингу цін, наявності та експорту звітів у формат CSV (готовий для відкриття в Excel).

## Стек технологій
* Python 3
* `requests` (HTTP-запити з кастомними заголовками User-Agent та таймаутами)
* `BeautifulSoup4` (парсинг HTML-структури та CSS-селектори)
* `csv` (експорт структурованих даних у кодуванні `utf-8-sig`)

## Запуск
```bash
pip install -r requirements.txt
python scraper.py