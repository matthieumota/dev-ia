"Démos des étapes 1 à 3 (lancer : python demo.py)"
from characters import Character


hero = Character('Aria', hp=100, attack=15)
goblin = Character('Gobelin', hp=40, attack=8)

print(hero.hit(goblin))  # Aria frappe Gobelin et inflige 15 dégâts.
print(goblin)            # Gobelin [██████░░░░] 25/40

goblin.take_damage(100)
print(goblin.is_alive)   # False
print(goblin)            # Gobelin [░░░░░░░░░░] 0/40


# Étape 2
from characters import Warrior, Mage, Archer

warrior = Warrior('Bjorn', hp=120, attack=12, armor=5)
mage = Mage('Merlin', hp=70, attack=10, mana=30)
print(mage.hit(warrior))  # Merlin lance une boule de feu sur Bjorn et inflige 15 dégâts.
print(warrior)            # Bjorn [█████████░] 105/120

# Il reste 20 de mana : 2 boules de feu, puis un coup de bâton (10 - 5 d'armure)
for _ in range(3):
    print(mage.hit(warrior))
print(mage.mana)          # 0

archer = Archer('Legolas', hp=80, attack=10)
for _ in range(5):
    print(archer.hit(mage))  # 10 dégâts, ou 30 sur un critique
print(mage)


# Étape 3
from items import Potion, Elixir, Bomb

hero.take_damage(40)
hero.inventory.add(Potion('Petite potion', 30))
print('Petite potion' in hero.inventory)          # True
print(hero.inventory.use('Petite potion', hero))  # Aria boit Petite potion et récupère 30 PV.
print(len(hero.inventory))                        # 0

hero.inventory.add(Elixir('Elixir', 20))
print(hero.inventory.use('Elixir', hero))         # Elixir est sans effet sur Aria.

goblins = [Character('Gobelin 1', hp=40, attack=8), Character('Gobelin 2', hp=40, attack=8)]
hero.inventory.add(Bomb('Bombe', 25))
print(hero.inventory.use('Bombe', hero, goblins)) # Aria lance Bombe : 2 ennemis touchés.
for goblin in goblins:
    print(goblin)                                 # Gobelin 1 [████░░░░░░] 15/40

try:
    hero.inventory.use('Bombe', hero, goblins)
except ValueError as error:
    print(error)                                  # Bombe n'est pas dans l'inventaire.
