from abc import ABC, abstractmethod

# Interface untuk Repository (CRUD Contract)
class IProductRepository(ABC):
    @abstractmethod
    def create(self, product):
        pass

    @abstractmethod
    def read_all(self):
        pass

    @abstractmethod
    def update(self, product_id, new_stock):
        pass

    @abstractmethod
    def delete(self, product_id):
        pass

# Interface untuk Koneksi Database
class IDatabaseConnection(ABC):
    @abstractmethod
    def get_cursor(self):
        pass
        
    @abstractmethod
    def commit(self):
        pass

    @abstractmethod
    def close(self):
        pass