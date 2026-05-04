"""
app/controllers/product_controller.py
Product Controller
Menerapkan: Inheritance (extends Controller), Polymorphism (method overriding)
            Association (ProductController ↔ Product Model & ProductView)
"""

from core.controller import Controller
from app.models.product import Product
from app.views.product_view import ProductView


class ProductController(Controller):
    """
    Product Controller - mewarisi Base Controller (Inheritance).
    Polymorphism: meng-override method index(), show(), store(), update(), destroy()
    Association: menggunakan Product model dan ProductView.
    """

    def __init__(self):
        super().__init__()
        # Association: Controller berasosiasi dengan Model dan View
        self.__model = Product()
        self.__view  = ProductView()

    # ── POLYMORPHISM: Override method dari base Controller ─────────────────────

    def index(self):
        """Tampilkan semua produk [OVERRIDE]"""
        self.render("product.index", "all products")
        products = self.__model.find_all()
        self.__view.show_list(products)
        return products

    def show(self, id: int):
        """Tampilkan detail satu produk [OVERRIDE]"""
        self.render("product.show", f"product id={id}")
        product = self.__model.find_by_id(id)
        self.__view.show_detail(product)
        return product

    def store(self, data: dict):
        """Tambah produk baru [OVERRIDE]"""
        self.render("product.store", data)
        try:
            product = self.__model.create(
                nama     = data.get("nama", ""),
                harga    = data.get("harga", 0),
                stok     = data.get("stok", 0),
                kategori = data.get("kategori", "Lainnya"),
            )
            self.__view.show_created(product)
            return product
        except ValueError as e:
            self.response(str(e), success=False)
            return None

    def update(self, id: int, data: dict):
        """Update produk [OVERRIDE]"""
        self.render("product.update", f"id={id}")
        product = self.__model.update_produk(
            product_id = id,
            nama       = data.get("nama"),
            harga      = data.get("harga"),
            stok       = data.get("stok"),
            kategori   = data.get("kategori"),
        )
        if product:
            self.__view.show_updated(product)
        else:
            self.__view.show_not_found(id)
        return product

    def destroy(self, id: int):
        """Hapus produk [OVERRIDE]"""
        self.render("product.destroy", f"id={id}")
        success = self.__model.delete(id)
        if success:
            self.__view.show_deleted(id)
        else:
            self.__view.show_not_found(id)
        return success

    # ── Additional Methods ────────────────────────────────────────────────────

    def by_kategori(self, kategori: str):
        """Filter produk berdasarkan kategori"""
        self.render("product.by_kategori", f"kategori={kategori}")
        products = self.__model.cari_by_kategori(kategori)
        self.__view.show_list(products)
        return products

    def set_diskon(self, rate: float):
        """Set discount rate untuk semua produk"""
        try:
            self.__model.set_discount_rate(rate)
            self.response(f"Diskon {rate*100:.0f}% berhasil diset")
        except ValueError as e:
            self.response(str(e), success=False)

    def tambah_stok(self, id: int, jumlah: int):
        """Tambah stok produk"""
        success = self.__model.tambah_stok(id, jumlah)
        if success:
            self.response(f"Stok produk ID {id} bertambah {jumlah} unit")
        else:
            self.__view.show_not_found(id)
        return success

    def get_model(self) -> Product:
        """Getter untuk model (digunakan controller lain)"""
        return self.__model
