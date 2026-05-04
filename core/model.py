"""
core/model.py
Base Model - Inti dari Mini MVC Framework
Menerapkan: Encapsulation, Base Class untuk Inheritance
"""


class Model:
    """
    Base Model Class
    Menyediakan operasi CRUD dasar menggunakan list sebagai penyimpanan in-memory.
    Semua model turunan akan mewarisi fungsionalitas ini.
    """

    # Class variable sebagai shared storage (simulasi database)
    __registry = {}

    def __init__(self):
        self._data = []          # Private: penyimpanan data internal
        self._next_id = 1        # Private: auto-increment ID
        self.__class_name = self.__class__.__name__  # Private: nama kelas

        # Daftarkan storage per kelas (agar tiap model punya storage sendiri)
        if self.__class_name not in Model.__registry:
            Model.__registry[self.__class_name] = {
                "data": [],
                "next_id": 1
            }

    # ── Getter / Setter (Encapsulation) ──────────────────────────────────────

    def get_data(self):
        """Getter untuk seluruh data"""
        return Model.__registry[self.__class_name]["data"]

    def get_next_id(self):
        """Getter untuk next ID"""
        return Model.__registry[self.__class_name]["next_id"]

    def _set_data(self, data):
        """Setter untuk data (protected)"""
        Model.__registry[self.__class_name]["data"] = data

    def _increment_id(self):
        """Increment auto-ID (protected)"""
        Model.__registry[self.__class_name]["next_id"] += 1

    # ── CRUD Operations ───────────────────────────────────────────────────────

    def save(self, record: dict) -> dict:
        """Simpan record baru ke storage"""
        record["id"] = self.get_next_id()
        self.get_data().append(record)
        self._increment_id()
        return record

    def find_all(self) -> list:
        """Ambil semua data"""
        return self.get_data()

    def find_by_id(self, record_id: int) -> dict | None:
        """Cari data berdasarkan ID"""
        for record in self.get_data():
            if record.get("id") == record_id:
                return record
        return None

    def update(self, record_id: int, new_data: dict) -> dict | None:
        """Update data berdasarkan ID"""
        for i, record in enumerate(self.get_data()):
            if record.get("id") == record_id:
                new_data["id"] = record_id
                self.get_data()[i] = new_data
                return new_data
        return None

    def delete(self, record_id: int) -> bool:
        """Hapus data berdasarkan ID"""
        data = self.get_data()
        for i, record in enumerate(data):
            if record.get("id") == record_id:
                data.pop(i)
                return True
        return False

    def count(self) -> int:
        """Hitung jumlah record"""
        return len(self.get_data())

    def __repr__(self):
        return f"<{self.__class_name} Model | Records: {self.count()}>"
