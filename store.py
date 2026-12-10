from typing import List, Tuple

import products


class Store:
    """Manages a collection of products and processes orders."""

    def __init__(self, product_list: List[products.Product]):
        """Initialize the store with a list of products."""
        self.products = list(product_list)

    def add_product(self, product: products.Product):
        """Add a product to the store."""
        self.products.append(product)

    def remove_product(self, product: products.Product):
        """Remove a product from the store if present."""
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Return the total quantity of all products in the store."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> List[products.Product]:
        """Return a list of all active products."""
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list: List[Tuple[products.Product, int]]) -> float:
        """Process a shopping list and return the total order price."""
        total_price = 0.0
        for product, quantity in shopping_list:
            if product not in self.products:
                raise ValueError(f"Product '{product.name}' is not listed in the store.")
            total_price += product.buy(quantity)
        return total_price


def main():
    """Run basic store tests."""
    test_product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = Store(test_product_list)
    active_products = best_buy.get_all_products()
    print(best_buy.get_total_quantity())
    print(best_buy.order([(active_products[0], 1), (active_products[1], 2)]))


if __name__ == "__main__":
    main()
