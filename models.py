from abc import ABC

class Cigarette(ABC):
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        self.type = "Generic"

    def __str__(self):
        # PERBAIKAN TAMPILAN HARGA
        formatted_price = "{:,.0f}".format(self.price).replace(",", ".")
        return f"[{self.type}] {self.name} - Rp{formatted_price} (Stok: {self.stock})"

class KretekCigarette(Cigarette):
    def __init__(self, name, price, stock):
        super().__init__(name, price, stock)
        self.type = "Kretek"

class FilterCigarette(Cigarette): # PERUBAHAN TIPE
    def __init__(self, name, price, stock):
        super().__init__(name, price, stock)
        self.type = "Filter"