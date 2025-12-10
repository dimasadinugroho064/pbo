from interfaces import IProductRepository, IDatabaseConnection
from models import KretekCigarette, FilterCigarette # <-- Import FilterCigarette

class MySQLProductRepository(IProductRepository):
    def __init__(self, db_connection: IDatabaseConnection):
        self.db = db_connection

    def create(self, product):
        cursor = self.db.get_cursor()
        sql = "INSERT INTO products (name, type, price, stock) VALUES (%s, %s, %s, %s)"
        val = (product.name, product.type, product.price, product.stock)
        cursor.execute(sql, val)
        self.db.commit()
        print("Data berhasil disimpan ke database.")

    def read_all(self):
        cursor = self.db.get_cursor()
        cursor.execute("SELECT * FROM products")
        results = cursor.fetchall()
        
        products = []
        for row in results:
            p_id, name, p_type, price, stock = row
            
            if p_type == "Kretek":
                obj = KretekCigarette(name, price, stock)
            else:
                # Jika di database masih tertulis "Putih" (data lama),
                # atau "Filter" (data baru), kita anggap sebagai FilterCigarette
                obj = FilterCigarette(name, price, stock)
            
            obj.id = p_id 
            products.append(obj)
        return products

    def update(self, product_id, new_stock):
        cursor = self.db.get_cursor()
        sql = "UPDATE products SET stock = %s WHERE id = %s"
        val = (new_stock, product_id)
        cursor.execute(sql, val)
        self.db.commit()

    def delete(self, product_id):
        cursor = self.db.get_cursor()
        sql = "DELETE FROM products WHERE id = %s"
        val = (product_id,)
        cursor.execute(sql, val)
        self.db.commit()