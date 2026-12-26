import re
import requests
from Model import MyItem  

class Scraper:
    BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

    def scrape_pages(self, pages=2):
        found_items = []

        for page_num in range(1, pages + 1):
            url = self.BASE_URL.format(page_num)
            response = requests.get(url, timeout=10)
            response.raise_for_status()

           
            cards = re.findall(r'<article class="product_pod">.*?</article>', response.text, re.S)

            for card_html in cards:
                title_match = re.search(r'title="([^"]+)"', card_html)
                price_match = re.search(r'<p class="price_color">.*?([\d.]+)', card_html, re.S)
                avail_match = re.search(r'<p class="instock availability">\s*(.*?)\s*</p>', card_html, re.S)

                title = title_match.group(1).strip() if title_match else "Unknown"
                price = float(price_match.group(1)) if price_match else 0.0
                availability = re.sub(r"<.*?>", "", avail_match.group(1)).strip() if avail_match else "Unknown"

                found_items.append(MyItem(title, price, availability))

        return found_items


def get_gbp_to_lkr_rate():
    response = requests.get("https://open.er-api.com/v6/latest/GBP", timeout=10)
    response.raise_for_status()
    data = response.json()
    return float(data["rates"]["LKR"])
