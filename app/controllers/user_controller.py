"""
app/controllers/user_controller.py
User Controller
Menerapkan: Inheritance (extends Controller), Polymorphism (method overriding)
"""

from core.controller import Controller
from app.models.user import User
from app.views.user_view import UserView


class UserController(Controller):
    """
    User Controller - mewarisi Base Controller.
    Polymorphism: meng-override semua method dari parent.
    """

    def __init__(self):
        super().__init__()
        self.__model = User()
        self.__view  = UserView()

    # ── POLYMORPHISM: Override method dari base Controller ─────────────────────

    def index(self):
        """Tampilkan semua user (tanpa password) [OVERRIDE]"""
        self.render("user.index", "all users")
        all_users = self.__model.find_all()
        # Hapus password dari tampilan (Encapsulation - data protection)
        safe_users = [{k: v for k, v in u.items() if k != "password"} for u in all_users]
        self.__view.show_list(safe_users)
        return safe_users

    def show(self, id: int):
        """Tampilkan detail user [OVERRIDE]"""
        self.render("user.show", f"user id={id}")
        user = self.__model.get_public_info(id)
        self.__view.show_detail(user)
        return user

    def store(self, data: dict):
        """Daftarkan user baru [OVERRIDE]"""
        self.render("user.store", {k: v for k, v in data.items() if k != "password"})
        try:
            user = self.__model.register(
                nama     = data.get("nama", ""),
                email    = data.get("email", ""),
                password = data.get("password", ""),
                alamat   = data.get("alamat", ""),
                role     = data.get("role", "customer"),
            )
            self.__view.show_registered(user)
            return user
        except ValueError as e:
            self.response(str(e), success=False)
            return None

    def update(self, id: int, data: dict):
        """Update profil user [OVERRIDE]"""
        self.render("user.update", f"id={id}")
        user = self.__model.update_profil(
            user_id = id,
            nama    = data.get("nama"),
            alamat  = data.get("alamat"),
        )
        if user:
            self.__view.show_updated(user)
        else:
            self.__view.show_not_found(id)
        return user

    def destroy(self, id: int):
        """Hapus user [OVERRIDE]"""
        self.render("user.destroy", f"id={id}")
        success = self.__model.delete(id)
        if success:
            self.__view.show_deleted(id)
        else:
            self.__view.show_not_found(id)
        return success

    # ── Additional Methods ────────────────────────────────────────────────────

    def login(self, email: str, password: str):
        """Proses login user"""
        self.render("user.login", f"email={email}")
        user = self.__model.login(email, password)
        if user:
            self.__view.show_login_success(user)
        else:
            self.__view.show_login_failed()
        return user

    def logout(self):
        """Proses logout"""
        self.__model.logout()
        self.response("Berhasil logout")

    def get_model(self) -> User:
        """Getter untuk model (digunakan controller lain)"""
        return self.__model
