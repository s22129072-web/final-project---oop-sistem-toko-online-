"""
app/views/cart_view.py
Cart View - Menampilkan output terkait keranjang belanja ke konsol
"""


class CartView:
    """View untuk menampilkan data keranjang belanja"""

    @staticmethod
    def format_rp(harga: float) -> str:
        return f"Rp {harga:,.0f}".replace(",", ".")

    @staticmethod
    def show_cart(items: list, total: float, user_nama: str = ""):
        label = f"KERANJANG BELANJA - {user_nama}" if user_nama else "KERANJANG BELANJA"
        print("\n" + "=" * 65)
        print(f"  🛒 {label}")
        print("=" * 65)
        if not items:
            print("  (Keranjang kosong)")
        else:
            print(f"  {'No':<4} {'Produk':<25} {'Harga':<15} {'Qty':<6} {'Subtotal'}")
            print("  " + "-" * 60)
            for i, item in enumerate(items, 1):
                harga_fmt    = CartView.format_rp(item['harga'])
                subtotal_fmt = CartView.format_rp(item['subtotal'])
                print(f"  {i:<4} {item['nama']:<25} {harga_fmt:<15} "
                      f"{item['jumlah']:<6} {subtotal_fmt}")
            print("  " + "-" * 60)
            print(f"  {'TOTAL':>52} {CartView.format_rp(total)}")
        print("=" * 65)

    @staticmethod
    def show_item_added(product_nama: str, jumlah: int):
        print(f"\n  ✅ '{product_nama}' x{jumlah} ditambahkan ke keranjang")

    @staticmethod
    def show_item_removed(product_id: int):
        print(f"\n  ✅ Produk ID {product_id} dihapus dari keranjang")

    @staticmethod
    def show_item_updated(product_id: int, jumlah: int):
        print(f"\n  ✅ Jumlah produk ID {product_id} diupdate menjadi {jumlah}")

    @staticmethod
    def show_cart_empty():
        print("\n  ⚠️  Keranjang belanja kosong!")

    @staticmethod
    def show_checkout_confirm(total: float):
        print(f"\n  💳 Total pembayaran: {CartView.format_rp(total)}")
        print("     Lanjutkan checkout? (Diproses otomatis)")
