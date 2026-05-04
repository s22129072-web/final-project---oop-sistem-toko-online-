"""
main.py
Entry Point - Demo Sistem Toko Online
Mini Framework MVC Berbasis OOP

Mendemonstrasikan semua fitur:
✅ CRUD Produk, User, Keranjang, Order
✅ Class & Object
✅ Inheritance
✅ Encapsulation
✅ Association / Aggregation
✅ Polymorphism
✅ Struktur MVC
"""

import sys
import os

# Pastikan root project ada di path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.app import App
from routes import routes


def section(title: str):
    """Helper untuk mencetak header section demo"""
    print("\n")
    print("╔" + "═" * 63 + "╗")
    print(f"║  {'🔷 ' + title:<61}║")
    print("╚" + "═" * 63 + "╝")


def demo_header():
    print("\n")
    print("╔" + "═" * 63 + "╗")
    print("║" + " " * 63 + "║")
    print("║   🏪  SISTEM TOKO ONLINE - MINI MVC FRAMEWORK              ║")
    print("║        Object Oriented Programming - UAS Project           ║")
    print("║" + " " * 63 + "║")
    print("╚" + "═" * 63 + "╝")


def main():
    demo_header()

    # ═══════════════════════════════════════════════════════════════
    # INISIALISASI APLIKASI
    # ═══════════════════════════════════════════════════════════════
    app = App(routes)
    app.show_routes()

    # ═══════════════════════════════════════════════════════════════
    # SECTION 1: MANAJEMEN PRODUK (Inheritance + Polymorphism)
    # ═══════════════════════════════════════════════════════════════
    section("1. MANAJEMEN PRODUK (CRUD)")

    # TAMBAH PRODUK (store → Polymorphism: override method dari BaseController)
    print("\n  📌 Menambahkan Produk...")
    app.dispatch("product.store", {"nama": "Laptop Asus",    "harga": 8500000, "stok": 10, "kategori": "Elektronik"})
    app.dispatch("product.store", {"nama": "Samsung Galaxy", "harga": 5500000, "stok": 5,  "kategori": "Elektronik"})
    app.dispatch("product.store", {"nama": "Kaos Polos",     "harga": 85000,   "stok": 50, "kategori": "Pakaian"})
    app.dispatch("product.store", {"nama": "Mie Goreng",     "harga": 3500,    "stok": 100,"kategori": "Makanan"})
    app.dispatch("product.store", {"nama": "Headphone Sony", "harga": 1200000, "stok": 8,  "kategori": "Elektronik"})

    # TAMPILKAN SEMUA PRODUK
    print("\n  📌 Daftar Semua Produk...")
    app.dispatch("product.index")

    # TAMPILKAN DETAIL PRODUK
    print("\n  📌 Detail Produk ID 1...")
    app.dispatch("product.show", 1)

    # UPDATE PRODUK
    print("\n  📌 Update Produk ID 3...")
    app.dispatch("product.update", 3, {"nama": "Kaos Premium", "harga": 120000, "stok": 45})

    # FILTER BY KATEGORI
    print("\n  📌 Filter Produk Kategori Elektronik...")
    app.dispatch("product.by_kategori", "Elektronik")

    # TAMBAH STOK
    print("\n  📌 Tambah Stok Produk ID 2 sebanyak 10...")
    app.dispatch("product.tambah_stok", 2, 10)

    # HAPUS PRODUK
    print("\n  📌 Hapus Produk ID 4 (Mie Goreng)...")
    app.dispatch("product.destroy", 4)

    # Tampilkan daftar setelah hapus
    print("\n  📌 Daftar Produk Setelah Dihapus...")
    app.dispatch("product.index")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 2: MANAJEMEN USER (Encapsulation - password hash)
    # ═══════════════════════════════════════════════════════════════
    section("2. MANAJEMEN USER (Encapsulation - password tersimpan sebagai hash)")

    # DAFTARKAN USER
    print("\n  📌 Mendaftarkan User...")
    app.dispatch("user.store", {
        "nama": "Budi Santoso", "email": "budi@mail.com",
        "password": "pass123", "alamat": "Jl. Merdeka No.1, Jakarta", "role": "customer"
    })
    app.dispatch("user.store", {
        "nama": "Siti Rahayu", "email": "siti@mail.com",
        "password": "siti456", "alamat": "Jl. Sudirman No.5, Bandung", "role": "customer"
    })
    app.dispatch("user.store", {
        "nama": "Admin Toko", "email": "admin@toko.com",
        "password": "admin999", "alamat": "Kantor Pusat", "role": "admin"
    })

    # TAMPILKAN SEMUA USER
    print("\n  📌 Daftar Semua User (tanpa password)...")
    app.dispatch("user.index")

    # DETAIL USER
    print("\n  📌 Detail User ID 1...")
    app.dispatch("user.show", 1)

    # LOGIN (Encapsulation: password di-hash sebelum dibandingkan)
    print("\n  📌 Proses Login...")
    app.dispatch("user.login", "budi@mail.com", "pass123")

    print("\n  📌 Login dengan password salah...")
    app.dispatch("user.login", "budi@mail.com", "wrongpass")

    # UPDATE USER
    print("\n  📌 Update Profil User ID 2...")
    app.dispatch("user.update", 2, {"nama": "Siti Rahayu Amelia", "alamat": "Jl. Asia Afrika No.10, Bandung"})

    # HAPUS USER
    print("\n  📌 Hapus User ID 3...")
    app.dispatch("user.destroy", 3)

    # ═══════════════════════════════════════════════════════════════
    # SECTION 3: KERANJANG BELANJA (Aggregation)
    # ═══════════════════════════════════════════════════════════════
    section("3. KERANJANG BELANJA (Aggregation: Cart memiliki banyak CartItem)")

    # USER 1 (Budi) belanja
    print("\n  📌 Budi menambahkan produk ke keranjang...")
    app.dispatch("cart.store", {"user_id": 1, "product_id": 1, "jumlah": 1})  # Laptop
    app.dispatch("cart.store", {"user_id": 1, "product_id": 5, "jumlah": 2})  # Headphone x2

    # USER 2 (Siti) belanja
    print("\n  📌 Siti menambahkan produk ke keranjang...")
    app.dispatch("cart.store", {"user_id": 2, "product_id": 3, "jumlah": 3})  # Kaos x3
    app.dispatch("cart.store", {"user_id": 2, "product_id": 2, "jumlah": 1})  # Samsung

    # LIHAT KERANJANG
    print("\n  📌 Keranjang Budi...")
    app.dispatch("cart.show", 1)

    print("\n  📌 Keranjang Siti...")
    app.dispatch("cart.show", 2)

    # UPDATE JUMLAH
    print("\n  📌 Budi mengubah jumlah Headphone jadi 1...")
    app.dispatch("cart.update", 1, {"product_id": 5, "jumlah": 1})

    # HAPUS ITEM
    print("\n  📌 Siti menghapus Samsung dari keranjang...")
    app.dispatch("cart.hapus_item", 2, 2)

    # LIHAT KERANJANG SETELAH UPDATE
    print("\n  📌 Keranjang Budi setelah update...")
    app.dispatch("cart.show", 1)

    print("\n  📌 Keranjang Siti setelah hapus...")
    app.dispatch("cart.show", 2)

    # ═══════════════════════════════════════════════════════════════
    # SECTION 4: CHECKOUT & ORDER (Association + Interaksi antar class)
    # ═══════════════════════════════════════════════════════════════
    section("4. CHECKOUT & ORDER (Association + Interaksi antar class)")

    # Ambil data keranjang dari Cart model langsung (shared class storage)
    from app.models.cart import Cart
    cart_model = Cart()

    budi_items = cart_model.get_items(1)
    budi_total = cart_model.get_total(1)

    # BUAT ORDER BUDI (Interaksi: Order → Cart → Product stok berkurang)
    print("\n  📌 Budi melakukan checkout...")
    order_budi = app.dispatch("order.store", {
        "user_id": 1,
        "items":   budi_items,
        "total":   budi_total,
        "alamat":  "Jl. Merdeka No.1, Jakarta",
    })
    if order_budi:
        cart_model.kosongkan(1)

    # Ambil keranjang Siti
    siti_items = cart_model.get_items(2)
    siti_total = cart_model.get_total(2)

    print("\n  📌 Siti melakukan checkout...")
    order_siti = app.dispatch("order.store", {
        "user_id": 2,
        "items":   siti_items,
        "total":   siti_total,
        "alamat":  "Jl. Asia Afrika No.10, Bandung",
    })
    if order_siti:
        cart_model.kosongkan(2)

    # TAMPILKAN SEMUA ORDER
    print("\n  📌 Daftar Semua Order...")
    app.dispatch("order.index")

    # DETAIL ORDER
    if order_budi:
        print(f"\n  📌 Detail Order Budi (ID: {order_budi['id']})...")
        app.dispatch("order.show", order_budi["id"])

    # UPDATE STATUS ORDER
    if order_budi:
        print(f"\n  📌 Update status order Budi → dibayar...")
        app.dispatch("order.update", order_budi["id"], {"status": "dibayar"})

        print(f"\n  📌 Update status order Budi → diproses...")
        app.dispatch("order.update", order_budi["id"], {"status": "diproses"})

        print(f"\n  📌 Update status order Budi → dikirim...")
        app.dispatch("order.update", order_budi["id"], {"status": "dikirim"})

        print(f"\n  📌 Update status order Budi → selesai...")
        app.dispatch("order.update", order_budi["id"], {"status": "selesai"})

    # COBA TRANSISI TIDAK VALID
    if order_siti:
        print(f"\n  📌 Coba transisi tidak valid (pending → selesai)...")
        app.dispatch("order.update", order_siti["id"], {"status": "selesai"})

    # BATALKAN ORDER SITI
    if order_siti:
        print(f"\n  📌 Batalkan order Siti...")
        app.dispatch("order.destroy", order_siti["id"])

    # ORDER BY USER
    print("\n  📌 Order milik Budi (user_id=1)...")
    app.dispatch("order.by_user", 1)

    # ORDER BY STATUS
    print("\n  📌 Order dengan status 'selesai'...")
    app.dispatch("order.by_status", "selesai")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 5: LAPORAN REVENUE
    # ═══════════════════════════════════════════════════════════════
    section("5. LAPORAN REVENUE")

    print("\n  📌 Produk setelah stok berkurang akibat order...")
    app.dispatch("product.index")

    print("\n  📌 Total Revenue dari order selesai...")
    app.dispatch("order.revenue")

    # ═══════════════════════════════════════════════════════════════
    # PENUTUP
    # ═══════════════════════════════════════════════════════════════
    print("\n")
    print("╔" + "═" * 63 + "╗")
    print("║                                                               ║")
    print("║   ✅  DEMO SELESAI - Semua fitur berhasil didemonstrasikan   ║")
    print("║                                                               ║")
    print("║   Fitur yang diimplementasikan:                               ║")
    print("║   ✔  Class & Object     ✔  Inheritance                       ║")
    print("║   ✔  Encapsulation      ✔  Association / Aggregation          ║")
    print("║   ✔  Polymorphism       ✔  Struktur MVC                       ║")
    print("║   ✔  CRUD Produk        ✔  CRUD User                          ║")
    print("║   ✔  Keranjang Belanja  ✔  Sistem Order                       ║")
    print("║                                                               ║")
    print("╚" + "═" * 63 + "╝\n")


if __name__ == "__main__":
    main()
