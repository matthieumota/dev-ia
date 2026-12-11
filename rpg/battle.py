import random


def ask_number(count: int) -> int:
    "Demande un nombre entre 1 et count, et redemande tant que la saisie est invalide"
    while True:
        try:
            choice = int(input('> '))
        except ValueError:
            print('Saisie invalide : entrez un nombre.')
            continue
        if 1 <= choice <= count:
            return choice
        print(f'Choisissez un nombre entre 1 et {count}.')


def ask_in_list(label: str, things: list):
    "Affiche « label : 1. A  2. B » et retourne l'élément choisi"
    options = '  '.join(f'{i}. {thing.name}' for i, thing in enumerate(things, 1))
    print(f'{label} : {options}')
    return things[ask_number(len(things)) - 1]


class Battle:
    def __init__(self, heroes: list, enemies: list, human: bool = False):
        self.heroes = heroes
        self.enemies = enemies
        self.human = human  # True : le joueur contrôle l'équipe des héros
        self.turn = 0

    @staticmethod
    def alive(team):
        return [character for character in team if character.is_alive]

    def player_action(self, character, enemies) -> str:
        "Demande au joueur ce que fait son personnage et retourne le message de l'action"
        while True:
            mana = f' (mana {character.mana})' if hasattr(character, 'mana') else ''
            print(f'Au tour de {character.name}{mana} :')
            print('1. Attaquer')
            print('2. Utiliser un objet')

            if ask_number(2) == 1:
                target = ask_in_list('Cible', self.alive(enemies))
                return character.hit(target)

            if len(character.inventory) == 0:
                print("L'inventaire est vide.")
                continue  # On revient au menu
            item = ask_in_list('Objet', character.inventory.items)
            return character.inventory.use(item.name, character, self.alive(enemies))

    def play_turn(self):
        self.turn += 1
        print(f'=== Tour {self.turn} ===')
        for team, enemies in [(self.heroes, self.enemies), (self.enemies, self.heroes)]:
            for character in self.alive(team):
                alive_enemies = self.alive(enemies)
                if not alive_enemies:
                    return
                if self.human and team is self.heroes:
                    print(self.player_action(character, enemies))
                else:
                    enemy = random.choice(alive_enemies)
                    print(character.hit(enemy))

    def is_over(self):
        return not self.alive(self.heroes) or not self.alive(self.enemies)

    def winner(self):
        return self.heroes if self.alive(self.heroes) else self.enemies

    def show(self):
        print()
        for left, right in zip(self.heroes, self.enemies):
            print(f'{str(left):<35}{right}')
        print()

    def run(self):
        if self.human:
            self.show()  # Le joueur voit les équipes avant de choisir
        while not self.is_over():
            self.play_turn()
            self.show()
        print(f"🏆 Victoire de l'équipe de {self.winner()[0].name} !")
