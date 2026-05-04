"""
app/models/cart.py
Cart Model
Menerapkan: Aggregation (Cart MEMILIKI banyak Product items)
            Inheritance (extends Model)
            Encapsulation
"""

from core.model import Model


class CartItem:
    """
    Representasi satu item dalam keranjang.
    Menerapkan Encapsulation dengan private attributes.
    """

    def __init__(self, product: dict, jumlah: int):
        self.__product = product   # Private
        self.__jumlah = jumlah     # Private

    # Getter / Setter
    def get_product(self) -> dict:
        return self.__product

    def get_jumlah(self) -> int:
        return self.__jumlah

    def set_jumlah(self, jumlah: int):
        if jumlah < 1:
            raise ValueError("Jumlah minimal 1")
        self.__jumlah = jumlah

    def get_subtotal(self) -> float:
        return self.__product["harga"] * self.__jumlah

    def to_dict(self) -> dict:
        return {
            "product_id": self.__product["id"],
            "nama":        self.__product["nama"],
            "harga":       self.__product["harga"],
            "jumlah":      self.__jumlah,
            "subtotal":    self.get_subtotal(),
        }

    def __repr__(self):
        return f"<CartItem: {self.__product['nama']} x{self.__jumlah}>"


class Cart(Model):
    """
    Cart Model - Keranjang Belanja (AGGREGATION)
    Cart MEMILIKI banyak CartItem (Aggregation).
    CartItem dapat exist tanpa Cart.
    """

    # Class-level storage agar state Cart dishare antar instance (singleton-like)
    _shared_carts: dict = {}

    def __init__(self):
        super().__init__()
        # Gunakan class-level storage (Aggregation: Cart memiliki banyak CartItem)
        self.__carts = Cart._shared_carts

    # ── Private Helper ────────────────────────────────────────────────────────

    def __get_user_cart(self, user_id: int) -> list:
        """Ambil cart milik user tertentu"""
        if user_id not in self.__carts:
            self.__carts[user_id] = []
        return self.__carts[user_id]

    # ── Business Logic ────────────────────────────────────────────────────────

    def tambah_item(self, user_id: int, product: dict, jumlah: int = 1) -> CartItem:
        """Tambahkan produk ke keranjang user"""
        cart = self.__get_user_cart(user_id)

        # Cek apakah produk sudah ada di cart
        for item in cart:
            if item.get_product()["id"] == product["id"]:
                item.set_jumlah(item.get_jumlah() + jumlah)
                return item

        # Produk belum ada, buat CartItem baru (Aggregation)
        new_item = CartItem(product, jumlah)
        cart.append(new_item)
        return new_item

    def hapus_item(self, user_id: int, product_id: int) -> bool:
        """Hapus produk dari keranjang"""
        cart = self.__get_user_cart(user_id)
        for i, item in enumerate(cart):
            if item.get_product()["id"] == product_id:
                cart.pop(i)
                return True
        return False

    def update_jumlah(self, user_id: int, product_id: int, jumlah: int) -> bool:
        """Update jumlah item di keranjang"""
        cart = self.__get_user_cart(user_id)
        for item in cart:
            if item.get_product()["id"] == product_id:
                if jumlah <= 0:
                    return self.hapus_item(user_id, product_id)
                item.set_jumlah(jumlah)
                return True
        return False

    def get_items(self, user_id: int) -> list[dict]:
        """Ambil semua item di keranjang sebagai dict"""
        cart = self.__get_user_cart(user_id)
        return [item.to_dict() for item in cart]

    def get_total(self, user_id: int) -> float:
        """Hitung total harga keranjang"""
        cart = self.__get_user_cart(user_id)
        return sum(item.get_subtotal() for item in cart)

    def get_total_items(self, user_id: int) -> int:
        """Hitung jumlah total item (qty)"""
        cart = self.__get_user_cart(user_id)
        return sum(item.get_jumlah() for item in cart)

    def kosongkan(self, user_id: int):
        """Kosongkan keranjang setelah checkout"""
        self.__carts[user_id] = []

    def is_empty(self, user_id: int) -> bool:
        """Cek apakah keranjang kosong"""
        return len(self.__get_user_cart(user_id)) == 0

    def __repr__(self):
        total_users = len(self.__carts)
        return f"<Cart Model | {total_users} active carts>"
