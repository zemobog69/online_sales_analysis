import random

from cart import Cart
from product import Product
from product_manager import ProductManager


def main() -> None:
    manager = ProductManager()

    manager.add_product(Product("Laptop Lenovo", 1450.00, 4))
    manager.add_product(Product("Bežični miš", 45.90, 12))
    manager.add_product(Product("Mehanička tastatura", 119.90, 8))
    manager.add_product(Product("Monitor 27 inča", 399.00, 6))
    manager.add_product(Product("USB-C adapter", 29.50, 15))

    # Demonstracija uklanjanja proizvoda.
    removed = manager.remove_product("USB-C adapter")
    if removed:
        print("Proizvod USB-C adapter je uklonjen iz inventara.")

    cart = Cart()

    # Nasumično biramo tri različita proizvoda iz inventara.
    selected_products = random.sample(manager.products, k=3)
    for product in selected_products:
        cart.add_product(product)

    cart.display_cart()
    print(f"\nUkupan iznos za naplatu: {cart.calculate_total():.2f} KM")


if __name__ == "__main__":
    main()
