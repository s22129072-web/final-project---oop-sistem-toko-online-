"""
app/controllers/order_controller.py
Order Controller
Menerapkan: Inheritance, Polymorphism, Association (Order ↔ User, Cart, Product)
"""

from core.controller import Controller
from app.models.order import Order
from app.models.user import User
from app.models.product import Product
from app.views.order_view import OrderView


class OrderController(Controller):
    """
    Order Controller - mewarisi Base Controller.
    Association: OrderController berasosiasi dengan Order, User, dan Product.
    Polymorphism: meng-override method dari parent.
    Interaksi antar class: Order berinteraksi dengan Cart, User, dan Product.
    """

    def __init__(self):
        super().__init__()
        # Association dengan multiple models
        self.__model         = Order()
        self.__user_model    = User()
        self.__product_model = Product()
        self.__view          = OrderView()

    # ── POLYMORPHISM: Override method dari base Controller ─────────────────────

    def index(self):
        """Tampilkan semua order [OVERRIDE]"""
        self.render("order.index", "all orders")
        orders = self.__model.find_all()
        self.__view.show_list(orders)
        return orders

    def show(self, id: int):
        """Tampilkan detail order [OVERRIDE]"""
        self.render("order.show", f"order_id={id}")
        order = self.__model.find_by_id(id)
        self.__view.show_detail(order)
        return order

    def store(self, data: dict):
        """
        Buat order baru dari keranjang belanja [OVERRIDE].
        Interaksi antar class: Mengambil data dari Cart, User, dan mengurangi stok Product.
        """
        self.render("order.store", data)
        user_id  = data.get("user_id")
        items    = data.get("items", [])
        total    = data.get("total", 0)
        alamat   = data.get("alamat", "")

        # Association: Ambil data user
        user = self.__user_model.get_public_info(user_id)
        if not user:
            self.response(f"User ID {user_id} tidak ditemukan", success=False)
            return None

        if not items:
            self.response("Keranjang kosong, tidak bisa checkout", success=False)
            return None

        try:
            # Kurangi stok produk (Interaksi antar class: Order → Product)
            for item in items:
                berhasil = self.__product_model.kurangi_stok(item["product_id"], item["jumlah"])
                if not berhasil:
                    self.response(
                        f"Stok '{item['nama']}' tidak cukup untuk checkout",
                        success=False
                    )
                    return None

            # Buat order
            order = self.__model.buat_order(
                user_id           = user_id,
                user_nama         = user["nama"],
                items             = items,
                total             = total,
                alamat_pengiriman = alamat,
            )
            self.__view.show_created(order)
            return order

        except ValueError as e:
            self.response(str(e), success=False)
            return None

    def update(self, id: int, data: dict):
        """Update status order [OVERRIDE]"""
        self.render("order.update", f"order_id={id}")
        new_status = data.get("status", "")
        try:
            order = self.__model.update_status(id, new_status)
            if order:
                self.__view.show_status_updated(order)
            else:
                self.__view.show_not_found(id)
            return order
        except ValueError as e:
            self.response(str(e), success=False)
            return None

    def destroy(self, id: int):
        """Batalkan order [OVERRIDE]"""
        self.render("order.destroy", f"order_id={id}")
        try:
            order = self.__model.batalkan_order(id)
            if order:
                self.__view.show_status_updated(order)
            else:
                self.__view.show_not_found(id)
            return order
        except ValueError as e:
            self.response(str(e), success=False)
            return None

    # ── Additional Methods ────────────────────────────────────────────────────

    def by_user(self, user_id: int):
        """Tampilkan order milik satu user"""
        self.render("order.by_user", f"user_id={user_id}")
        orders = self.__model.get_by_user(user_id)
        self.__view.show_list(orders)
        return orders

    def by_status(self, status: str):
        """Filter order berdasarkan status"""
        self.render("order.by_status", f"status={status}")
        orders = self.__model.get_by_status(status)
        self.__view.show_list(orders)
        return orders

    def revenue(self):
        """Tampilkan total revenue"""
        self.render("order.revenue", "total revenue")
        total = self.__model.get_total_revenue()
        self.__view.show_revenue(total)
        return total

    def get_model(self) -> Order:
        return self.__model
