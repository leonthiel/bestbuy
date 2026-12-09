class Product:

    name = "Product Name"
    price = 0.00
    quantity = 0
    active = False

    def __init__(self, name: str, price: float, quantity: int):
        if not name or not str(name).strip():
            raise ValueError("Der Produktname darf nicht leer sein.")
        if price < 0:
            raise ValueError("Der Preis darf nicht negativ sein.")
        if quantity < 0:
            raise ValueError("Die Menge darf nicht negativ sein.")

        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.active = True

    def get_quantity(self) -> int:
        return self.quantity

    def set_quantity(self, quantity):
        if quantity < 0:
            raise ValueError("Die Menge darf nicht negativ sein.")
        self.quantity = int(quantity)
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        display_price = int(self.price) if self.price.is_integer() else self.price
        print(f"{self.name}, Price: {display_price}, Quantity: {self.quantity}")

    def buy(self, quantity: int) -> float:
        if not self.active:
            raise Exception(
                "Das Produkt ist derzeit nicht aktiv und kann nicht gekauft werden."
            )

        if quantity <= 0:
            raise ValueError("Die Kaufmenge muss größer als 0 sein.")

        if quantity > self.quantity:
            raise ValueError("Nicht genügend Ware auf Lager.")

        total_price = float(self.price * quantity)
        self.set_quantity(self.quantity - quantity)

        return total_price


def main():
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    mac = Product("MacBook Air M2", price=1450, quantity=100)

    print(bose.buy(50))
    print(mac.buy(100))
    print(mac.is_active())

    bose.show()
    mac.show()

    bose.set_quantity(1000)
    bose.show()

if __name__ == "__main__":
    main()