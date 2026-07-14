from product import Product


class ProductManager:
    """Upravlja kolekcijom dostupnih proizvoda."""

    def __init__(self) -> None:
        self.products: list[Product] = []

    def add_product(self, product: Product) -> None:
        """Dodaje proizvod u inventar."""
        self.products.append(product)

    def display_all_products(self) -> None:
        """Prikazuje sve proizvode iz inventara."""
        if not self.products:
            print("Inventar je prazan.")
            return

        print("\n--- DOSTUPNI PROIZVODI ---")
        for product in self.products:
            print(product.display_info())

    def calculate_inventory_value(self) -> float:
        """Računa ukupnu vrednost svih proizvoda u inventaru."""
        return sum(product.total_value() for product in self.products)

    def remove_product(self, product_name: str) -> bool:
        """Uklanja prvi proizvod čije se ime podudara sa prosleđenim imenom."""
        for product in self.products:
            if product.name.lower() == product_name.lower():
                self.products.remove(product)
                return True
        return False

    def find_product(self, product_name: str) -> Product | None:
        """Pronalazi proizvod prema imenu."""
        for product in self.products:
            if product.name.lower() == product_name.lower():
                return product
        return None
