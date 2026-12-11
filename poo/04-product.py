"Une classe Produit avec prix calculé"
class Product:
    def __init__(self, name, price, tax_rate=20):
        self.name = name
        self.price = price
        self.tax_rate = tax_rate

    @property
    def price(self):
        return round(self._price, 2)

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError('Prix négatif')
        self._price = value

    @property
    def price_with_tax(self):
        return round(self.price * (1 + self.tax_rate / 100), 2)

    def apply_discount(self, discount):
        self.price = self.price * (1 - discount / 100)

p = Product('Clavier', 66.66)
print(p.price_with_tax)  # 79.99
p.apply_discount(10)
print(p.price)           # 59.99
#p.price = -5             # ValueError
