"""
routes.py
Konfigurasi Routing - Mendefinisikan semua route dalam aplikasi.
Format: "nama_route": "NamaController@method"
"""

routes = {
    # ── Product Routes ────────────────────────────────────────────────────────
    "product.index":       "ProductController@index",
    "product.show":        "ProductController@show",
    "product.store":       "ProductController@store",
    "product.update":      "ProductController@update",
    "product.destroy":     "ProductController@destroy",
    "product.by_kategori": "ProductController@by_kategori",
    "product.tambah_stok": "ProductController@tambah_stok",

    # ── User Routes ───────────────────────────────────────────────────────────
    "user.index":          "UserController@index",
    "user.show":           "UserController@show",
    "user.store":          "UserController@store",
    "user.update":         "UserController@update",
    "user.destroy":        "UserController@destroy",
    "user.login":          "UserController@login",
    "user.logout":         "UserController@logout",

    # ── Cart Routes ───────────────────────────────────────────────────────────
    "cart.show":           "CartController@show",
    "cart.store":          "CartController@store",
    "cart.update":         "CartController@update",
    "cart.hapus_item":     "CartController@hapus_item",

    # ── Order Routes ──────────────────────────────────────────────────────────
    "order.index":         "OrderController@index",
    "order.show":          "OrderController@show",
    "order.store":         "OrderController@store",
    "order.update":        "OrderController@update",
    "order.destroy":       "OrderController@destroy",
    "order.by_user":       "OrderController@by_user",
    "order.by_status":     "OrderController@by_status",
    "order.revenue":       "OrderController@revenue",
}
