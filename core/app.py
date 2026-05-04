"""
core/app.py
Application & Router - Inti dari Mini MVC Framework
Menerapkan: Association (App ↔ Controller), Routing Engine
"""

import importlib


class App:
    """
    Application Router Class
    Bertanggung jawab atas routing request ke controller yang sesuai.
    Menerapkan Association: App berasosiasi dengan berbagai Controller.
    """

    def __init__(self, routes: dict):
        self.__routes = routes          # Private: tabel routing
        self.__controllers = {}         # Private: cache controller instances
        self.__request_log = []         # Private: log semua request

    # ── Getter / Setter ───────────────────────────────────────────────────────

    def get_routes(self) -> dict:
        return self.__routes

    def get_request_log(self) -> list:
        return self.__request_log

    def add_route(self, route_name: str, handler: str):
        """Tambah route baru secara dinamis"""
        self.__routes[route_name] = handler

    # ── Routing Engine ────────────────────────────────────────────────────────

    def dispatch(self, route: str, *args, **kwargs):
        """
        Dispatch request ke controller & method yang sesuai.
        Format route handler: "ControllerClass@method"
        """
        if route not in self.__routes:
            print(f"\n  ❌ ROUTE ERROR: Route '{route}' tidak ditemukan!")
            print(f"     Route tersedia: {list(self.__routes.keys())}")
            return None

        handler = self.__routes[route]
        self.__request_log.append({"route": route, "handler": handler})

        try:
            controller_name, method_name = handler.split("@")
            controller = self.__resolve_controller(controller_name)

            if not hasattr(controller, method_name):
                print(f"  ❌ METHOD ERROR: Method '{method_name}' tidak ada di {controller_name}")
                return None

            method = getattr(controller, method_name)
            return method(*args, **kwargs)

        except Exception as e:
            print(f"  ❌ DISPATCH ERROR: {e}")
            return None

    def __resolve_controller(self, controller_name: str):
        """
        Resolve dan instantiate controller (Private method).
        Menggunakan lazy loading + caching.
        """
        if controller_name not in self.__controllers:
            # Map nama controller ke module-nya
            controller_map = {
                "ProductController": "app.controllers.product_controller",
                "UserController":    "app.controllers.user_controller",
                "CartController":    "app.controllers.cart_controller",
                "OrderController":   "app.controllers.order_controller",
            }

            if controller_name not in controller_map:
                raise ValueError(f"Controller '{controller_name}' tidak terdaftar")

            module = importlib.import_module(controller_map[controller_name])
            cls = getattr(module, controller_name)
            self.__controllers[controller_name] = cls()

        return self.__controllers[controller_name]

    def show_routes(self):
        """Tampilkan semua route yang terdaftar"""
        print("\n" + "=" * 50)
        print("  📋 REGISTERED ROUTES")
        print("=" * 50)
        for route, handler in self.__routes.items():
            print(f"  [{route:25s}] → {handler}")
        print("=" * 50)

    def __repr__(self):
        return f"<App | Routes: {len(self.__routes)} | Requests: {len(self.__request_log)}>"
