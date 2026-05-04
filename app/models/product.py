"""
app/models/product.py
Product Model
Menerapkan: Inheritance (extends Model), Encapsulation (private + getter/setter)
"""

from core.model import Model


class Product(Model):
    """
    Product Model - mewarisi Base Model
    Merepresentasikan produk dalam sistem toko online.
    """

    # Kategori valid (class variable)
    VALID_CATEGORIES = ["Elektronik", "Pakaian", "Makanan", "Minuman", "Lainnya"]

    def __init__(self):
        super().__init__()             # Panggil constructor parent
        self.__discount_rate = 0.0    # Private: rate diskon default

    # ── Getter / Setter (Encapsulation) ──────────────────────────────────────

    def get_discount_rate(self) -> float:
        return self.__discount_rate

    def set_discount_rate(self, rate: float):
        if not (0.0 <= rate <= 1.0):
            raise ValueError("Discount rate harus antara 0.0 dan 1.0")
        self.__discount_rate = rate

    # ── Business Logic ────────────────────────────────────────────────────────

    def create(self, nama: str, harga: float, stok: int, kategori: str = "Lainnya") -> dict:
        """Buat produk baru dengan validasi"""
        if harga <= 0:
            raise ValueError("Harga harus lebih dari 0")
        if stok < 0:
            raise ValueError("Stok tidak boleh negatif")
        if kategori not in self.VALID_CATEGORIES:
            kategori = "Lainnya"

        record = {
            "nama": nama,
            "harga": float(harga),
            "stok": int(stok),
            "kategori": kategori,
        }
        return self.save(record)

    def get_harga_diskon(self, product_id: int) -> float | None:
        """Hitung harga setelah diskon"""
        product = self.find_by_id(product_id)
        if product:
            return product["harga"] * (1 - self.__discount_rate)
        return None

    def kurangi_stok(self, product_id: int, jumlah: int) -> bool:
        """Kurangi stok produk setelah pembelian"""
        product = self.find_by_id(product_id)
        if not product:
            return False
        if product["stok"] < jumlah:
            return False
        product["stok"] -= jumlah
        return True

    def tambah_stok(self, product_id: int, jumlah: int) -> bool:
        """Tambah stok produk"""
        product = self.find_by_id(product_id)
        if not product:
            return False
        product["stok"] += jumlah
        return True

    def cari_by_kategori(self, kategori: str) -> list:
        """Filter produk berdasarkan kategori"""
        return [p for p in self.find_all() if p.get("kategori") == kategori]

    def update_produk(self, product_id: int, nama: str = None,
                      harga: float = None, stok: int = None,
                      kategori: str = None) -> dict | None:
        """Update produk (partial update)"""
        product = self.find_by_id(product_id)
        if not product:
            return None
        updated = {
            "nama":     nama     or product["nama"],
            "harga":    float(harga) if harga is not None else product["harga"],
            "stok":     int(stok)    if stok is not None else product["stok"],
            "kategori": kategori or product["kategori"],
        }
        return self.update(product_id, updated)

    def format_harga(self, harga: float) -> str:
        """Format harga ke format Rupiah"""
        return f"Rp {harga:,.0f}".replace(",", ".")

    def __repr__(self):
        return f"<Product Model | {self.count()} produk>"
