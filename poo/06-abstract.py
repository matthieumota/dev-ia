from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    def describe(self):
        return f'{type(self).__name__} d\'aire {self.area():.2f}'


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


print(Circle(2).describe())  # Circle d'aire 12.57
#Shape()                      # TypeError: Can't instantiate abstract class Shape

from abc import ABC, abstractmethod

class Employee(ABC): 
    def __init__(self, name: str):
        self.name = name

    def __str__(self):
        return f'{self.name} : {self.monthly()} €'

    @abstractmethod
    def monthly(self) -> int:
        pass

class Permanent(Employee):
    def __init__(self, name: str, salary: int):
        super().__init__(name)
        self.salary = salary

    def monthly(self) -> int:
        return self.salary

class Manager(Permanent):
    def __init__(self, name: str, salary: int, team: list[Employee]):
        super().__init__(name, salary)
        self.team = team

    def monthly(self):
        return super().monthly() * (1 + 10 / 100 * len(self.team))

class Freelance(Employee):
    def __init__(self, name: str, daily_rate: int, days: int):
        super().__init__(name)
        self.daily_rate = daily_rate
        self.days = days

    def monthly(self):
        return self.daily_rate * self.days

def payroll(employees: list[Employee]):
    total = sum(employee.monthly() for employee in employees)
    return f'{total} €'

team = [Permanent('Alice', 2500), Freelance('Bob', 400, 10)]
boss = Manager('Chloé', 4000, team)
for e in team + [boss]:
    print(e)
# Alice : 2500.00 €
# Bob : 4000.00 €
# Chloé : 4800.00 €
print(payroll(team + [boss]))  # 11300.0
