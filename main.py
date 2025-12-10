from database import MySQLConnection
from repositories import MySQLProductRepository
from services import InventoryService
from models import KretekCigarette, FilterCigarette # <-- Import FilterCigarette

# Konfigurasi Database
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "", 
    "database": "pabrik_rokok_db"
}

def main():
    try:
        db_conn = MySQLConnection(**DB_CONFIG)
        repository = MySQLProductRepository(db_conn)
        service = InventoryService(repository)
    except Exception as e:
        print(f"Gagal koneksi database: {e}")
        return

    while True:
        print("\n=== PABRIK ROKOK MANAGER ===")
        print("1. Tambah Produk Baru")
        print("2. Lihat Semua Produk")
        print("3. Update Stok")
        print("4. Hapus Produk")
        print("5. Keluar")
        
        choice = input("Pilih menu: ")

        if choice == '1':
            name = input("Nama Rokok: ")
            price = float(input("Harga: "))
            stock = int(input("Stok Awal: "))
            
            # --- BAGIAN INI DIUBAH ---
            p_type = input("Tipe (1: Kretek, 2: Filter): ") # Label diubah
            
            if p_type == '1':
                product = KretekCigarette(name, price, stock)
            else:
                product = FilterCigarette(name, price, stock) # Pakai class baru
            # -------------------------
                
            service.add_product(product)

        elif choice == '2':
            print("\n--- Daftar Produk ---")
            products = service.get_all_products()
            if not products:
                print("Data kosong.")
            for p in products:
                print(f"ID: {p.id} | {p}")

        elif choice == '3':
            pid = int(input("Masukkan ID Produk: "))
            new_stock = int(input("Masukkan Stok Baru: "))
            service.update_stock(pid, new_stock)
            print("Stok berhasil diupdate.")

        elif choice == '4':
            pid = int(input("Masukkan ID Produk yang akan dihapus: "))
            service.delete_product(pid)
            print("Produk berhasil dihapus.")

        elif choice == '5':
            db_conn.close()
            print("Aplikasi ditutup.")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()