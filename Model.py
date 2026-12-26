import csv


class InvalidPriceError(Exception):
    pass


class MyItem:
    def __init__(self, Title, PriceGBP, Availble):
        self.Title = Title
        self.PriceGBP = PriceGBP
        self.Availble = Availble

    @property
    def PriceGBP(self):
        return self._PriceGBP

    @PriceGBP.setter
    def PriceGBP(self, InsertMoney):
        amount = float(InsertMoney)
        if amount < 0:
            raise InvalidPriceError("Invalid Amount")
        self._PriceGBP = amount

    def toDicrectory(self):
        return {
            "Title": self.Title,
            "PriceGBP": self._PriceGBP,
            "Availble": self.Availble,
        }

    def __str__(self):
        return f"Title : {self.Title} || Price GBP {self.PriceGBP} || Availble {self.Availble}"

    def __eq__(self, value):
        if not isinstance(value, MyItem):
            return False
        return self.Title == value.Title


class Inventory:
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def AddItem(self, item):
        self.items.append(item)

    def FindItem(self, TitleValue):
        result = []
        for item in self.items:
            if TitleValue.lower() in item.Title.lower():
                result.append(item)
        return result

    def DeleteItem(self, IndexNum):
        self.items.pop(IndexNum)

    def Summary(self):
        if not self.items:
            return "No Book Item "

        prices = [item.PriceGBP for item in self.items]
        count = len(prices)
        return {
            "Count": count,
            "Min": min(prices),
            "Max": max(prices),
            "Avg": sum(prices) / count,
        }


class Exporter:
    def export(self, path, inventory, rate):
        raise NotImplementedError


class ConvertToCSV(Exporter):
    def export(self, path, inventory, rate):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Title", "Price GBP", "Price (Rs)", "Available"])

            for item in inventory.items:
                sl_price = round(item.PriceGBP * rate, 2)
                writer.writerow([item.Title, item.PriceGBP, sl_price, item.Availble])
