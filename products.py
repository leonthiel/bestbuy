class Product:
    """Represents a product in the store."""

    name = "Product Name"
    price = 0.00
    quantity = 0
    active = False

    def __init__(self, name: str, price: float, quantity: int):
        """Initialize a product with name, price, and quantity."""
        if not name or not str(name).strip():
            raise ValueError("Product name cannot be empty.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.active = True

    def get_quantity(self) -> int:
        """Return the available quantity."""
        return self.quantity

    def set_quantity(self, quantity):
        """Update the quantity and deactivate if it reaches zero."""
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = int(quantity)
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        """Return True if the product is active."""
        return self.active

    def activate(self):
        """Activate the product."""
        self.active = True

    def deactivate(self):
        """Deactivate the product."""
        self.active = False

    def show(self):
        """Print product details."""
        display_price = int(self.price) if self.price.is_integer() else self.price
        print(f"{self.name}, Price: {display_price}, Quantity: {self.quantity}")

    def buy(self, quantity: int) -> float:
        """Purchase a given quantity and return the total price."""
        if not self.active:
            raise Exception(
                "Product is currently inactive and cannot be purchased."
            )

        if quantity <= 0:
            raise ValueError("Purchase quantity must be greater than 0.")

        if quantity > self.quantity:
            raise ValueError("Not enough stock available.")

        total_price = float(self.price * quantity)
        self.set_quantity(self.quantity - quantity)

        return total_price


def main():
    """Run basic product tests."""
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
