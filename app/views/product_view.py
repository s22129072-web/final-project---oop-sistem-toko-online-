"""
app/views/product_view.py
Product View - Menampilkan output terkait produk ke konsol
"""


class ProductView:
    """View untuk menampilkan data produk"""

    @staticmethod
    def format_rp(harga: float) -> str:
        return f"Rp {harga:,.0f}".replace(",", ".")

    @staticmethod
    def show_list(products: list):
        """Tampilkan daftar semua produk"""
        print("\n" + "=" * 65)
        print("  🛍️  DAFTAR PRODUK")
        print("=" * 65)
        if not products:
            print("  (Belum ada produk)")
        else:
            print(f"  {'ID':<5} {'Nama':<25} {'Harga':<18} {'Stok':<8} {'Kategori'}")
            print("  " + "-" * 62)
            for p in products:
                harga_fmt = ProductView.format_rp(p['harga'])
                stok_icon = "✅" if p['stok'] > 0 else "❌"
                print(f"  {p['id']:<5} {p['nama']:<25} {harga_fmt:<18} "
                      f"{stok_icon} {p['stok']:<5} {p['kategori']}")
        print("=" * 65)

    @staticmethod
    def show_detail(product: dict):
        """Tampilkan detail satu produk"""
        if not product:
            print("\n  ❌ Produk tidak ditemukan!")
            return
        print("\n" + "=" * 45)
        print("  📦 DETAIL PRODUK")
        print("=" * 45)
        print(f"  ID       : {product['id']}")
        print(f"  Nama     : {product['nama']}")
        print(f"  Harga    : {ProductView.format_rp(product['harga'])}")
        print(f"  Stok     : {product['stok']} unit")
        print(f"  Kategori : {product['kategori']}")
        print("=" * 45)

    @staticmethod
    def show_created(product: dict):
        print(f"\n  ✅ Produk '{product['nama']}' berhasil ditambahkan (ID: {product['id']})")

    @staticmethod
    def show_updated(product: dict):
        print(f"\n  ✅ Produk ID {product['id']} berhasil diupdate")

    @staticmethod
    def show_deleted(product_id: int):
        print(f"\n  ✅ Produk ID {product_id} berhasil dihapus")

    @staticmethod
    def show_not_found(product_id: int):
        print(f"\n  ❌ Produk ID {product_id} tidak ditemukan!")

    @staticmethod
    def show_stok_habis(nama: str):
        print(f"\n  ⚠️  Stok '{nama}' tidak mencukupi!")
