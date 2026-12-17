from abc import ABC, abstractmethod

class Menu(ABC):
    @abstractmethod
    def harga(self) -> int:
        ...

class Minuman(Menu):
    def __init__(self, nama: str, harga: int, dingin: bool = True) -> None:
        self.nama = nama
        self._harga = harga
        self.dingin = dingin

    def harga(self) -> int:
        return self._harga

class Makanan(Menu):
    def __init__(self, nama: str, harga: int) -> None:
        self.nama = nama
        self._harga = harga

    def harga(self) -> int:
        return self._harga

def total_pesanan(pesanan: list[Menu]) -> int:
    subtotal = sum(item.harga() for item in pesanan)
    return int(subtotal * 1.1)
