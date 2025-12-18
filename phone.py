class Phone:
    def __init__(
        self,
        brand: str,
        model: str,
        price: float,
        color: str,
        storage_gb: int,
        is_in_stock: bool, 
    ) -> None:
        self.brand: str = brand
        self.model: str = model
        self.price: float = price
        self.color: str = color
        self.storage_gb: int = storage_gb
        self.is_in_stock: bool = is_in_stock

    def get_full_name(self) -> str:
        return f"{self.brand} {self.model}"

    def apply_discount(self, discount_percent: float) -> None:
        self.price = self.price * (1 - discount_percent / 100)

    def check_availability(self) -> str:
        return "В наличии" if self.is_in_stock else "Нет в наличии"

    def __str__(self) -> str:
        return (
            f"{self.get_full_name()} | "
            f"Цвет: {self.color} | "
            f"Память: {self.storage_gb}GB | "
            f"Цена: {self.price:.2f} | "
            f"Статус: {self.check_availability()}"
        )
        

phone1 = Phone("Apple", "iPhone", 999.0, "Black", 128, True)
phone2 = Phone("Samsung", "Galaxy", 699.0, "Silver", 256, True)
phone3 = Phone("Xiaomi", "Redmi", 249.0, "Blue", 64, False)

print(phone1.get_full_name())
print(phone1.check_availability())
print(phone1)

print(phone2.get_full_name())
print(phone2.check_availability())
phone2.apply_discount(5)
print(phone2)

print(phone3.get_full_name())
print(phone3.check_availability())
phone3.apply_discount(20)
print(phone3)
