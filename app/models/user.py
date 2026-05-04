"""
app/models/user.py
User Model
Menerapkan: Inheritance (extends Model), Encapsulation (private password)
"""

import hashlib
from core.model import Model


class User(Model):
    """
    User Model - mewarisi Base Model
    Merepresentasikan pengguna/pelanggan toko online.
    Encapsulation diterapkan pada password (tersimpan dalam hash).
    """

    ROLES = ["customer", "admin"]

    def __init__(self):
        super().__init__()
        self.__logged_in_user = None   # Private: session user yang login

    # ── Getter / Setter ───────────────────────────────────────────────────────

    def get_logged_in(self) -> dict | None:
        return self.__logged_in_user

    def set_logged_in(self, user: dict):
        self.__logged_in_user = user

    def logout(self):
        self.__logged_in_user = None

    # ── Private Methods ───────────────────────────────────────────────────────

    def __hash_password(self, password: str) -> str:
        """Hash password dengan SHA-256 (Private method)"""
        return hashlib.sha256(password.encode()).hexdigest()

    def __validate_email(self, email: str) -> bool:
        """Validasi format email sederhana (Private method)"""
        return "@" in email and "." in email.split("@")[-1]

    # ── Business Logic ────────────────────────────────────────────────────────

    def register(self, nama: str, email: str, password: str,
                 alamat: str = "", role: str = "customer") -> dict:
        """Daftarkan user baru"""
        if not self.__validate_email(email):
            raise ValueError(f"Format email '{email}' tidak valid")

        # Cek email duplikat
        for user in self.find_all():
            if user.get("email") == email:
                raise ValueError(f"Email '{email}' sudah terdaftar")

        if role not in self.ROLES:
            role = "customer"

        record = {
            "nama":     nama,
            "email":    email,
            "password": self.__hash_password(password),   # Disimpan sbg hash
            "alamat":   alamat,
            "role":     role,
        }
        return self.save(record)

    def login(self, email: str, password: str) -> dict | None:
        """Login user"""
        hashed = self.__hash_password(password)
        for user in self.find_all():
            if user.get("email") == email and user.get("password") == hashed:
                # Buat salinan tanpa password untuk session
                session = {k: v for k, v in user.items() if k != "password"}
                self.set_logged_in(session)
                return session
        return None

    def update_profil(self, user_id: int, nama: str = None,
                      alamat: str = None) -> dict | None:
        """Update profil user"""
        user = self.find_by_id(user_id)
        if not user:
            return None
        updated = {
            "nama":     nama   or user["nama"],
            "email":    user["email"],
            "password": user["password"],
            "alamat":   alamat or user["alamat"],
            "role":     user["role"],
        }
        return self.update(user_id, updated)

    def get_public_info(self, user_id: int) -> dict | None:
        """Ambil info user tanpa password (safe public data)"""
        user = self.find_by_id(user_id)
        if user:
            return {k: v for k, v in user.items() if k != "password"}
        return None

    def __repr__(self):
        return f"<User Model | {self.count()} users>"
