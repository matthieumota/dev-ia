from math import gcd

"Gérer les fractions"
class Fraction:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ZeroDivisionError('Dénominateur nul')
        if denominator < 0:
            numerator, denominator = -numerator, -denominator

        divisor = gcd(numerator, denominator)
        self.numerator = numerator // divisor
        self.denominator = denominator // divisor

    @classmethod
    def from_string(cls, text):
        try:
            numerator, denominator = text.split('/')
        except:
            numerator = text
            denominator = 1

        return cls(int(numerator), int(denominator))

    def __str__(self):
        return f'{self.numerator}/{self.denominator}'

    def __repr__(self):
        return f'Fraction({self.numerator}, {self.denominator})'

    def __add__(self: "Fraction", other: "Fraction"):
        return Fraction(self.numerator * other.denominator + other.numerator * self.denominator, self.denominator * other.denominator)

    def __mul__(self: "Fraction", other: "Fraction"):
        return Fraction(self.numerator * other.numerator, self.denominator * other.denominator)

    def __eq__(self: "Fraction", other: "Fraction"):
        return self.numerator == other.numerator and self.denominator == other.denominator

    def __lt__(self: "Fraction", other: "Fraction"):
        return self.numerator * other.denominator < self.denominator * other.numerator

c = Fraction.from_string('4')
print(c)
a = Fraction(1, 2)
b = Fraction(1, 3)
print(a + b)                  # 5/6
print(a * b)                  # 1/6
print(repr(a))
print(Fraction(2, 4) == a)   # True
print(sorted([a, b, Fraction(3, 4)]))  # [Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)]
