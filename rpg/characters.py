"Les personnages du jeu de rôle"
import random

from items import Inventory


class Character:
    def __init__(self, name: str, hp: int, attack: int):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.inventory = Inventory()  # Composition : un personnage A un inventaire

    @property
    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, amount: int) -> int:
        "Retire des PV sans descendre sous 0, retourne les dégâts réellement subis"
        damage = min(amount, self.hp)
        self.hp -= damage
        return damage

    def heal(self, amount: int):
        "Rend des PV sans dépasser max_hp"
        self.hp = min(self.max_hp, self.hp + amount)

    def hit(self, target: "Character") -> str:
        damage = target.take_damage(self.attack)
        return f'{self.name} frappe {target.name} et inflige {damage} dégâts.'

    def __str__(self) -> str:
        filled = round(10 * self.hp / self.max_hp)
        bar = '█' * filled + '░' * (10 - filled)
        return f'{self.name} [{bar}] {self.hp}/{self.max_hp}'


class Warrior(Character):
    def __init__(self, name: str, hp: int, attack: int, armor: int):
        super().__init__(name, hp, attack)
        self.armor = armor

    def take_damage(self, amount: int) -> int:
        "L'armure réduit chaque coup, mais on prend toujours au moins 1"
        reduced = max(1, amount - self.armor)
        return super().take_damage(reduced)


class Mage(Character):
    def __init__(self, name: str, hp: int, attack: int, mana: int):
        super().__init__(name, hp, attack)
        self.mana = mana

    def hit(self, target: Character) -> str:
        if self.mana < 10:
            return super().hit(target)  # Plus de mana : un coup de bâton
        self.mana -= 10
        damage = target.take_damage(self.attack * 2)
        return f'{self.name} lance une boule de feu sur {target.name} et inflige {damage} dégâts.'


class Archer(Character):
    def hit(self, target: Character) -> str:
        if random.random() < 0.3:
            damage = target.take_damage(self.attack * 3)
            return f'{self.name} décoche un coup critique sur {target.name} et inflige {damage} dégâts !'
        return super().hit(target)
