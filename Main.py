import requests
from Model import ConvertToCSV, Inventory, InvalidPriceError, MyItem
from Scraper import Scraper, get_gbp_to_lkr_rate
from storage import load_json, save_json

ITEMS_FILE_PATH = "items.json"


class Scanner:
    """Reads and converts user input from the console."""

    def next_line(self, input_val):
        return input(input_val).strip()

    def next_int(self, input_val):
        return int(input(input_val).strip())

    def next_float(self, input_val):
        return float(input(input_val).strip())


def main():
    scanner = Scanner()
    inventory = Inventory()
    load_json(ITEMS_FILE_PATH, inventory)
    scraper = Scraper()
    gbp_to_lkr_rate = 1.0

    while True:
        print("\n1.Scrape  2.List  3.Add  4.Search  5.Delete  6.Convert LKR  7.Export  0.Exit")
        menu_choice = scanner.next_line("Choice: ")

        try:
            if menu_choice == "0":
                save_json(ITEMS_FILE_PATH, inventory)
                break
            elif menu_choice == "1":
                for scraped_item in scraper.scrape_pages(2):
                    inventory.AddItem(scraped_item)
                print(f"Loaded {len(inventory)} items.")
            elif menu_choice == "2":
                for index, item in enumerate(inventory.items):
                    lkr_price = item.PriceGBP * gbp_to_lkr_rate
                    print(f"{index}: {item} | LKR {lkr_price:.2f}")
            elif menu_choice == "3":
                title = scanner.next_line("Title: ")
                price_gbp = scanner.next_float("Price (GBP): ")
                availability = scanner.next_line("Availability: ") or "In stock"
                inventory.AddItem(MyItem(title, price_gbp, availability))
            elif menu_choice == "4":
                keyword = scanner.next_line("Keyword: ")
                for matched_item in inventory.FindItem(keyword):
                    print(matched_item)
            elif menu_choice == "5":
                item_index = scanner.next_int("Index: ")
                inventory.DeleteItem(item_index)
            elif menu_choice == "6":
                gbp_to_lkr_rate = get_gbp_to_lkr_rate()
                print(f"1 GBP = {gbp_to_lkr_rate:.2f} LKR")
            elif menu_choice == "7":
            
                ConvertToCSV().export("items.csv", inventory, gbp_to_lkr_rate)
                print("Exported summary.txt and items.csv")
            else:
                print("Invalid choice.")
        except (ValueError, IndexError, InvalidPriceError, requests.RequestException) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
