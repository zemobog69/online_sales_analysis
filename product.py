class Product:
    """Predstavlja proizvod u online prodavnici."""

    def __init__(self, name: str, price: float, quantity: int) -> None:
        if not name.strip():
            raise ValueError("Naziv proizvoda ne sme biti prazan.")
        if price < 0:
            raise ValueError("Cena ne može biti negativna.")
        if quantity < 0:
            raise ValueError("Količina ne može biti negativna.")

        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)

    def display_info(self) -> str:
        """Vraća formatirane informacije o proizvodu."""
        return (
            f"Proizvod: {self.name} | "
            f"Cena: {self.price:.2f} KM | "
            f"Količina: {self.quantity}"
        )

    def update_quantity(self, new_quantity: int) -> None:
        """Ažurira dostupnu količinu proizvoda."""
        if new_quantity < 0:
            raise ValueError("Količina ne može biti negativna.")
        self.quantity = int(new_quantity)

    def total_value(self) -> float:
        """Vraća ukupnu vrednost zalihe ovog proizvoda."""
        return self.price * self.quantity
