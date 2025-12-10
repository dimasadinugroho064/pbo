# File: ui.py
# Tanggung Jawab: Menangani interaksi dengan pengguna (Console UI)

import sys
from services import PabrikManager

class ConsoleUI:
    def __init__(self, manager: PabrikManager):
        self.manager = manager

    def run(self):
        while True:
            print("\n=== SISTEM MANAJEMEN PABRIK ROKOK ===")
            print("1. Tambah Produksi Baru")
            print("2. Lihat Semua Inventori")
            print("3. Update Stok & Harga")
            print("4. Hapus Produk")
            print("5. Keluar")
            
            pilihan = input("Pilih menu (1-5): ")

            if pilihan == '1':
                try:
                    merk = input("Nama Merk: ")
                    nikotin = float(input("Kandungan Nikotin (mg): "))
                    tar = float(input("Kandungan Tar (mg): "))
                    stok = int(input("Jumlah Stok Awal: "))
                    harga = float(input("Harga Per Bungkus: "))
                    self.manager.tambah_produksi(merk, nikotin, tar, stok, harga)
                except ValueError:
                    print("Input tidak valid! Pastikan angka dimasukkan dengan benar.")

            elif pilihan == '2':
                self.manager.lihat_inventori()

            elif pilihan == '3':
                try:
                    uid = int(input("Masukkan ID Rokok: "))
                    stok = int(input("Stok Baru: "))
                    harga = float(input("Harga Baru: "))
                    self.manager.edit_stok_harga(uid, stok, harga)
                except ValueError:
                    print("Input harus angka.")

            elif pilihan == '4':
                try:
                    uid = int(input("Masukkan ID Rokok yang akan dihapus: "))
                    confirm = input("Yakin hapus? (y/n): ")
                    if confirm.lower() == 'y':
                        self.manager.hapus_produk(uid)
                except ValueError:
                    print("ID harus angka.")

            elif pilihan == '5':
                print("Terima kasih telah menggunakan sistem.")
                sys.exit()
            else:
                print("Pilihan tidak dikenal.")