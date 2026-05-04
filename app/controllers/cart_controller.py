"""
app/controllers/cart_controller.py
Cart Controller
Menerapkan: Inheritance, Polymorphism, Association dengan Product & User model
"""

from core.controller import Controller
from app.models.cart import Cart
from app.models.product import Product
from app.models.user import User
from app.views.cart_view import CartView


class CartController(Controller):
    """
    Cart Controller - mewarisi Base Controller.
    Association: CartController berasosiasi dengan Cart, Product, dan User.
    Polymorphism: meng-override method dari parent.
    """

    def __init__(self):
        super().__init__()
        # Association dengan multiple models
        self.__model         = Cart()
        self.__product_model = Product()
        self.__user_model    = User()
        self.__view          = CartView()

    # ── POLYMORPHISM: Override method dari base Controller ─────────────────────

    def index(self):
        """Alias: gunakan show() dengan user_id [OVERRIDE]"""
        self.render("cart.index", "use show(user_id) instead")
        print("  ℹ️  Gunakan cart.show dengan user_id")

    def show(self, id: int):
        """Tampilkan keranjang milik user [OVERRIDE]"""
        self.render("cart.show", f"user_id={id}")
        user = self.__user_model.get_public_info(id)
        user_nama = user["nama"] if user else f"User {id}"
        items = self.__model.get_items(id)
        total = self.__model.get_total(id)
        self.__view.show_cart(items, total, user_nama)
        return {"items": items, "total": total}

    def store(self, data: dict):
        """Tambah item ke keranjang [OVERRIDE]"""
        self.render("cart.store", data)
        user_id    = data.get("user_id")
        product_id = data.get("product_id")
        jumlah     = data.get("jumlah", 1)

        product = self.__product_model.find_by_id(product_id)
        if not product:
            self.response(f"Produk ID {product_id} tidak ditemukan", success=False)
            return None

        if product["stok"] < jumlah:
            self.__view.show_stok_habis(product["nama"]) if hasattr(self.__view, 'show_stok_habis') \
                else self.response(f"Stok '{product['nama']}' tidak cukup", success=False)
            return None

        item = self.__model.tambah_item(user_id, product, jumlah)
        self.__view.show_item_added(product["nama"], jumlah)
        return item

    def update(self, id: int, data: dict):
        """Update jumlah item di keranjang [OVERRIDE]"""
        self.render("cart.update", f"user_id={id}")
        product_id = data.get("product_id")
        jumlah     = data.get("jumlah", 1)
        success    = self.__model.update_jumlah(id, product_id, jumlah)
        if success:
            self.__view.show_item_updated(product_id, jumlah)
        else:
            self.response(f"Item tidak ditemukan di keranjang user {id}", success=False)
        return success

    def destroy(self, id: int):
        """Hapus item dari keranjang [OVERRIDE] - id = product_id"""
        self.render("cart.destroy", f"product_id={id}")
        # Untuk simplisitas, method ini dipanggil via hapus_item
        self.__view.show_item_removed(id)

    # ── Additional Methods ────────────────────────────────────────────────────

    def hapus_item(self, user_id: int, product_id: int):
        """Hapus satu item dari keranjang"""
        self.render("cart.hapus_item", f"user_id={user_id}, product_id={product_id}")
        success = self.__model.hapus_item(user_id, product_id)
        if success:
            self.__view.show_item_removed(product_id)
        else:
            self.response("Item tidak ditemukan di keranjang", success=False)
        return success

    def get_total(self, user_id: int) -> float:
        """Ambil total harga keranjang"""
        return self.__model.get_total(user_id)

    def get_items(self, user_id: int) -> list:
        """Ambil semua item keranjang"""
        return self.__model.get_items(user_id)

    def is_empty(self, user_id: int) -> bool:
        """Cek apakah keranjang kosong"""
        return self.__model.is_empty(user_id)

    def kosongkan(self, user_id: int):
        """Kosongkan keranjang (dipanggil setelah checkout)"""
        self.__model.kosongkan(user_id)

    def get_model(self) -> Cart:
        return self.__model

    def show_stok_habis(self, nama: str):
        self.response(f"Stok '{nama}' tidak mencukupi", success=False)
