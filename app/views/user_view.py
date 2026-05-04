"""
app/views/user_view.py
User View - Menampilkan output terkait user ke konsol
"""


class UserView:
    """View untuk menampilkan data user"""

    @staticmethod
    def show_list(users: list):
        print("\n" + "=" * 60)
        print("  👥 DAFTAR USER")
        print("=" * 60)
        if not users:
            print("  (Belum ada user)")
        else:
            print(f"  {'ID':<5} {'Nama':<20} {'Email':<25} {'Role'}")
            print("  " + "-" * 56)
            for u in users:
                icon = "👑" if u.get("role") == "admin" else "👤"
                print(f"  {u['id']:<5} {u['nama']:<20} {u['email']:<25} {icon} {u['role']}")
        print("=" * 60)

    @staticmethod
    def show_detail(user: dict):
        if not user:
            print("\n  ❌ User tidak ditemukan!")
            return
        print("\n" + "=" * 45)
        print("  👤 DETAIL USER")
        print("=" * 45)
        print(f"  ID     : {user['id']}")
        print(f"  Nama   : {user['nama']}")
        print(f"  Email  : {user['email']}")
        print(f"  Alamat : {user.get('alamat', '-')}")
        print(f"  Role   : {user.get('role', 'customer')}")
        print("=" * 45)

    @staticmethod
    def show_registered(user: dict):
        print(f"\n  ✅ User '{user['nama']}' berhasil didaftarkan (ID: {user['id']})")

    @staticmethod
    def show_login_success(user: dict):
        print(f"\n  ✅ Selamat datang, {user['nama']}! (Role: {user['role']})")

    @staticmethod
    def show_login_failed():
        print("\n  ❌ Email atau password salah!")

    @staticmethod
    def show_updated(user: dict):
        print(f"\n  ✅ Profil User ID {user['id']} berhasil diupdate")

    @staticmethod
    def show_deleted(user_id: int):
        print(f"\n  ✅ User ID {user_id} berhasil dihapus")

    @staticmethod
    def show_not_found(user_id: int):
        print(f"\n  ❌ User ID {user_id} tidak ditemukan!")
