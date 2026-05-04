"""
app/models/order.py
Order Model
Menerapkan: Association (Order BERASOSIASI dengan User dan Cart items)
            Inheritance (extends Model)
            Encapsulation
"""

from core.model import Model
from datetime import datetime


class Order(Model):
    """
    Order Model - Pesanan (ASSOCIATION)
    Order berasosiasi dengan User (via user_id) dan menyimpan snapshot Cart items.
    Association: Order tahu tentang User, namun User bisa exist tanpa Order.
    """

    STATUS = ["pending", "dibayar", "diproses", "dikirim", "selesai", "dibatalkan"]

    def __init__(self):
        super().__init__()
        self.__status_transitions = {
            "pending":     ["dibayar", "dibatalkan"],
            "dibayar":     ["diproses", "dibatalkan"],
            "diproses":    ["dikirim"],
            "dikirim":     ["selesai"],
            "selesai":     [],
            "dibatalkan":  [],
        }

    # ── Private Helpers ───────────────────────────────────────────────────────

    def __generate_kode_order(self, order_id: int) -> str:
        """Generate kode order unik (Private)"""
        timestamp = datetime.now().strftime("%Y%m%d")
        return f"ORD-{timestamp}-{order_id:04d}"

    def __can_transition(self, current: str, new_status: str) -> bool:
        """Validasi transisi status (Private)"""
        allowed = self.__status_transitions.get(current, [])
        return new_status in allowed

    # ── Business Logic ────────────────────────────────────────────────────────

    def buat_order(self, user_id: int, user_nama: str, items: list[dict],
                   total: float, alamat_pengiriman: str) -> dict:
        """
        Buat order baru.
        ASSOCIATION: Menyimpan user_id sebagai referensi ke User.
        """
        if not items:
            raise ValueError("Order tidak boleh kosong")
        if total <= 0:
            raise ValueError("Total order tidak valid")

        record = {
            "user_id":          user_id,
            "user_nama":        user_nama,      # Snapshot nama user
            "items":            items,          # Snapshot items dari Cart
            "total":            total,
            "status":           "pending",
            "alamat_pengiriman": alamat_pengiriman,
            "tanggal_order":    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "kode_order":       "",             # Diisi setelah save
        }

        saved = self.save(record)
        # Generate kode setelah dapat ID
        saved["kode_order"] = self.__generate_kode_order(saved["id"])
        return saved

    def update_status(self, order_id: int, new_status: str) -> dict | None:
        """Update status order dengan validasi transisi"""
        order = self.find_by_id(order_id)
        if not order:
            return None

        if new_status not in self.STATUS:
            raise ValueError(f"Status '{new_status}' tidak valid")

        if not self.__can_transition(order["status"], new_status):
            raise ValueError(
                f"Tidak bisa dari '{order['status']}' ke '{new_status}'. "
                f"Status valid: {self.__status_transitions[order['status']]}"
            )

        order["status"] = new_status
        return order

    def get_by_user(self, user_id: int) -> list:
        """Ambil semua order milik user tertentu (Association query)"""
        return [o for o in self.find_all() if o.get("user_id") == user_id]

    def get_by_status(self, status: str) -> list:
        """Filter order berdasarkan status"""
        return [o for o in self.find_all() if o.get("status") == status]

    def get_total_revenue(self) -> float:
        """Hitung total revenue dari semua order selesai"""
        return sum(
            o["total"] for o in self.find_all()
            if o.get("status") == "selesai"
        )

    def batalkan_order(self, order_id: int) -> dict | None:
        """Batalkan order"""
        return self.update_status(order_id, "dibatalkan")

    def __repr__(self):
        return f"<Order Model | {self.count()} orders>"
