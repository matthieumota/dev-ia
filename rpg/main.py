"Lance une partie : python main.py"
from battle import Battle
from characters import Character, Warrior, Mage
from items import Potion, Elixir, Bomb


heroes = [Warrior('Bjorn', hp=120, attack=12, armor=5), Mage('Merlin', hp=70, attack=10, mana=30)]
monsters = [Character('Gobelin', hp=40, attack=8), Character('Orc', hp=60, attack=14)]

heroes[0].inventory.add(Potion('Petite potion', 30))
heroes[0].inventory.add(Bomb('Bombe', 25))
heroes[1].inventory.add(Elixir('Elixir', 20))
heroes[1].inventory.add(Potion('Petite potion', 30))

try:
    Battle(heroes, monsters, human=True).run()
except (KeyboardInterrupt, EOFError):  # Ctrl+C ou Ctrl+D
    print('\nPartie abandonnée.')
