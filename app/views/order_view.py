"""
app/views/order_view.py
Order View - Menampilkan output terkait pesanan ke konsol
"""


class OrderView:
    """View untuk menampilkan data order/pesanan"""

    STATUS_ICON = {
        "pending":    "⏳",
        "dibayar":    "💰",
        "diproses":   "⚙️ ",
        "dikirim":    "🚚",
        "selesai":    "✅",
        "dibatalkan": "❌",
    }

    @staticmethod
    def format_rp(harga: float) -> str:
        return f"Rp {harga:,.0f}".replace(",", ".")

    @staticmethod
    def show_list(orders: list):
        print("\n" + "=" * 75)
        print("  📋 DAFTAR PESANAN")
        print("=" * 75)
        if not orders:
            print("  (Belum ada pesanan)")
        else:
            print(f"  {'ID':<5} {'Kode Order':<22} {'Pembeli':<18} {'Total':<18} {'Status'}")
            print("  " + "-" * 70)
            for o in orders:
                icon    = OrderView.STATUS_ICON.get(o['status'], "❓")
                total_f = OrderView.format_rp(o['total'])
                print(f"  {o['id']:<5} {o['kode_order']:<22} {o['user_nama']:<18} "
                      f"{total_f:<18} {icon} {o['status']}")
        print("=" * 75)

    @staticmethod
    def show_detail(order: dict):
        if not order:
            print("\n  ❌ Order tidak ditemukan!")
            return
        icon = OrderView.STATUS_ICON.get(order['status'], "❓")
        print("\n" + "=" * 55)
        print("  🧾 DETAIL PESANAN")
        print("=" * 55)
        print(f"  Kode Order  : {order['kode_order']}")
        print(f"  Tanggal     : {order['tanggal_order']}")
        print(f"  Pembeli     : {order['user_nama']}")
        print(f"  Pengiriman  : {order['alamat_pengiriman']}")
        print(f"  Status      : {icon} {order['status'].upper()}")
        print(f"\n  {'Produk':<25} {'Qty':<6} {'Harga':<15} {'Subtotal'}")
        print("  " + "-" * 52)
        for item in order.get("items", []):
            subtotal = OrderView.format_rp(item['subtotal'])
            harga    = OrderView.format_rp(item['harga'])
            print(f"  {item['nama']:<25} {item['jumlah']:<6} {harga:<15} {subtotal}")
        print("  " + "-" * 52)
        print(f"  {'TOTAL':>48} {OrderView.format_rp(order['total'])}")
        print("=" * 55)

    @staticmethod
    def show_created(order: dict):
        print(f"\n  ✅ Order '{order['kode_order']}' berhasil dibuat!")
        print(f"     Total: {OrderView.format_rp(order['total'])}")

    @staticmethod
    def show_status_updated(order: dict):
        icon = OrderView.STATUS_ICON.get(order['status'], "❓")
        print(f"\n  ✅ Status order '{order['kode_order']}' → {icon} {order['status'].upper()}")

    @staticmethod
    def show_revenue(total: float):
        print(f"\n  💹 Total Revenue (order selesai): {OrderView.format_rp(total)}")

    @staticmethod
    def show_not_found(order_id: int):
        print(f"\n  ❌ Order ID {order_id} tidak ditemukan!")
