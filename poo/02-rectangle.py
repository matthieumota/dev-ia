"La classe Rectangle"
class Rectangle:
    width: int
    height: int

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def area(self) -> int:
        return self.width * self.height

    def perimeter(self) -> int:
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        return self.width == self.height

"Une objet a instance de Rectangle"
a = Rectangle(10, 4)
Rectangle.width = 5
print(a.area())
print(a.perimeter())
print(a.is_square())

b = Rectangle(4, 4)
print(b.area())
print(b.perimeter())
print(b.is_square())
