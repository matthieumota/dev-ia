"Les objets et l'inventaire"
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Item(ABC):
    name: str

    @abstractmethod
    def use(self, character, enemies=()) -> str:
        "Utilise l'objet et retourne un message"


@dataclass
class Potion(Item):
    amount: int

    def use(self, character, enemies=()) -> str:
        before = character.hp
        character.heal(self.amount)
        healed = character.hp - before  # Ce qui a vraiment été soigné
        return f'{character.name} boit {self.name} et récupère {healed} PV.'


@dataclass
class Elixir(Item):
    amount: int

    def use(self, character, enemies=()) -> str:
        # Pas d'import de Mage ici : characters.py importe déjà items.py
        if not hasattr(character, 'mana'):
            return f'{self.name} est sans effet sur {character.name}.'
        character.mana += self.amount
        return f'{character.name} boit {self.name} et récupère {self.amount} de mana.'


@dataclass
class Bomb(Item):
    damage: int

    def use(self, character, enemies=()) -> str:
        for enemy in enemies:
            enemy.take_damage(self.damage)
        return f'{character.name} lance {self.name} : {len(enemies)} ennemis touchés.'


class Inventory:
    def __init__(self):
        self.items = []

    def add(self, item: Item):
        self.items.append(item)

    def use(self, name: str, character, enemies=()) -> str:
        for item in self.items:
            if item.name == name:
                self.items.remove(item)
                return item.use(character, enemies)
        raise ValueError(f"{name} n'est pas dans l'inventaire.")

    def __len__(self) -> int:
        return len(self.items)

    def __contains__(self, name: str) -> bool:
        return any(item.name == name for item in self.items)
