# Online Sales Analysis

Python OOP projekat za upravljanje proizvodima, inventarom i korpom kupca. Projekat je izrađen kao vežba rada sa Git granama, commitovima, spajanjem grana, rešavanjem konflikata i GitHub dokumentacijom.

## Funkcionalnosti

- dodavanje proizvoda u inventar;
- prikaz proizvoda;
- ažuriranje količine proizvoda;
- računanje ukupne vrednosti inventara;
- uklanjanje proizvoda prema imenu;
- dodavanje proizvoda u korpu;
- prikaz sadržaja korpe;
- računanje ukupnog iznosa za naplatu;
- zaštita poverljivih podataka pomoću `.gitignore` datoteke.

## Struktura projekta

- `product.py` – klasa `Product`;
- `product_manager.py` – klasa `ProductManager`;
- `cart.py` – klasa `Cart`;
- `main.py` – pokretanje i demonstracija projekta;
- `.gitignore` – ignoriše `config.json`, screenshotove i privremene Python datoteke;
- `config.json` – testna lokalna datoteka sa poverljivim podacima, ne postavlja se na GitHub;
- `git_url.txt` – URL GitHub profila ili repozitorijuma;
- `screenshots/` – lokalni snimci ekrana za predaju, ignorisani u Gitu.

## Pokretanje programa

```bash
python main.py
```

## Git grane

Tokom razvoja koriste se sledeće grane:

- `main`
- `add-product-removal`
- `add-cart-functionality`

## Autor

Jovan Ivic
