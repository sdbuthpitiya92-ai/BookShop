import json
from Model import Inventory, MyItem


def save_json(path: str, inventory: Inventory):
    
    converted_books = []

    with open(path, "w", encoding="UTF-8") as f:
        for book in inventory.items:
            BookDictory = book.toDicrectory()
            converted_books.append(BookDictory)

        json.dump(converted_books, f, indent=2)

def load_json(path: str, inventory: Inventory):
    try:
        with open(path, "r", encoding="UTF-8") as f:
            rows = json.load(f)
        inventory.items = [MyItem(**r) for r in rows]
    except FileNotFoundError:
        inventory.items = []
