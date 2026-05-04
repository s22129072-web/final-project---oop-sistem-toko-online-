"""
core/controller.py
Base Controller - Inti dari Mini MVC Framework
Menerapkan: Encapsulation, Polymorphism (method overriding di subclass)
"""


class Controller:
    """
    Base Controller Class
    Menyediakan method dasar untuk semua controller turunan.
    Polymorphism diterapkan melalui method index(), show(), store(), update(), destroy()
    yang di-override oleh masing-masing controller.
    """

    def __init__(self):
        self.__name = self.__class__.__name__  # Private attribute

    # ── Getter ────────────────────────────────────────────────────────────────

    def get_name(self) -> str:
        """Getter untuk nama controller"""
        return self.__name

    # ── Core Methods ──────────────────────────────────────────────────────────

    def render(self, view: str, data: any = None):
        """
        Render view dengan data yang diberikan.
        Method ini bertindak sebagai jembatan Controller → View.
        """
        print(f"\n[{self.__name}] Rendering '{view}' with data: {data}")

    def response(self, message: str, success: bool = True, data: any = None):
        """Standar response dari controller"""
        status = "✅ SUCCESS" if success else "❌ ERROR"
        print(f"\n  {status}: {message}")
        if data is not None:
            return data
        return success

    # ── Method Template (Polymorphism - akan di-override) ─────────────────────

    def index(self):
        """Tampilkan semua data - HARUS di-override"""
        raise NotImplementedError(f"{self.__name}.index() belum diimplementasikan")

    def show(self, id: int):
        """Tampilkan satu data - HARUS di-override"""
        raise NotImplementedError(f"{self.__name}.show() belum diimplementasikan")

    def store(self, data: dict):
        """Simpan data baru - HARUS di-override"""
        raise NotImplementedError(f"{self.__name}.store() belum diimplementasikan")

    def update(self, id: int, data: dict):
        """Update data - HARUS di-override"""
        raise NotImplementedError(f"{self.__name}.update() belum diimplementasikan")

    def destroy(self, id: int):
        """Hapus data - HARUS di-override"""
        raise NotImplementedError(f"{self.__name}.destroy() belum diimplementasikan")

    def __repr__(self):
        return f"<Controller: {self.__name}>"
