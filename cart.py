from product import Product


class Cart:
    """Predstavlja korpu kupca."""

    def __init__(self) -> None:
        self.cart_items: list[Product] = []

    def add_product(self, product: Product) -> None:
        """Dodaje proizvod u korpu."""
        self.cart_items.append(product)

    def calculate_total(self) -> float:
        """Računa ukupan iznos za naplatu."""
        return sum(product.price for product in self.cart_items)

    def display_cart(self) -> None:
        """Prikazuje proizvode koji se nalaze u korpi."""
        if not self.cart_items:
            print("Korpa je prazna.")
            return

        print("\n--- SADRŽAJ KORPE ---")
        for index, product in enumerate(self.cart_items, start=1):
            print(f"{index}. {product.name} - {product.price:.2f} KM")
