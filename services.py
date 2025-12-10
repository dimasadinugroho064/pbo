from interfaces import IProductRepository

class InventoryService:
    def __init__(self, repository: IProductRepository):
        self.repository = repository

    def add_product(self, product):
        # Validasi bisnis logic (contoh)
        if product.price < 0:
            print("Error: Harga tidak boleh negatif.")
            return
        self.repository.create(product)

    def get_all_products(self):
        return self.repository.read_all()

    def update_stock(self, product_id, amount):
        if amount < 0:
            print("Error: Stok tidak boleh negatif.")
            return
        self.repository.update(product_id, amount)

    def delete_product(self, product_id):
        self.repository.delete(product_id)