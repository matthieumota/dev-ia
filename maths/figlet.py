import numpy as np

FONT = {
    'A': ['.###.', '#...#', '#####', '#...#', '#...#'],
    'B': ['####.', '#...#', '####.', '#...#', '####.'],
    'C': ['.####', '#....', '#....', '#....', '.####'],
    'D': ['####.', '#...#', '#...#', '#...#', '####.'],
    'E': ['#####', '#....', '####.', '#....', '#####'],
    'F': ['#####', '#....', '####.', '#....', '#....'],
    'G': ['.####', '#....', '#..##', '#...#', '.###.'],
    'H': ['#...#', '#...#', '#####', '#...#', '#...#'],
    'I': ['#####', '..#..', '..#..', '..#..', '#####'],
    'J': ['#####', '...#.', '...#.', '#..#.', '.##..'],
    'K': ['#...#', '#..#.', '###..', '#..#.', '#...#'],
    'L': ['#....', '#....', '#....', '#....', '#####'],
    'M': ['#...#', '##.##', '#.#.#', '#...#', '#...#'],
    'N': ['#...#', '##..#', '#.#.#', '#..##', '#...#'],
    'O': ['.###.', '#...#', '#...#', '#...#', '.###.'],
    'P': ['####.', '#...#', '####.', '#....', '#....'],
    'Q': ['.###.', '#...#', '#.#.#', '#..#.', '.##.#'],
    'R': ['####.', '#...#', '####.', '#..#.', '#...#'],
    'S': ['.####', '#....', '.###.', '....#', '####.'],
    'T': ['#####', '..#..', '..#..', '..#..', '..#..'],
    'U': ['#...#', '#...#', '#...#', '#...#', '.###.'],
    'V': ['#...#', '#...#', '#...#', '.#.#.', '..#..'],
    'W': ['#...#', '#...#', '#.#.#', '##.##', '#...#'],
    'X': ['#...#', '.#.#.', '..#..', '.#.#.', '#...#'],
    'Y': ['#...#', '.#.#.', '..#..', '..#..', '..#..'],
    'Z': ['#####', '...#.', '..#..', '.#...', '#####'],
    ' ': ['...', '...', '...', '...', '...'],
    '-': ['...', '...', '###', '...', '...'],
}

# Écrire letter(c), qui renvoie la matrice de la lettre c : un tableau NumPy de 0 et de 1. Afficher letter('A')
def letter(char):
    result = []
    for r in FONT[char.upper()]:
        row = []
        for c in r:
            row.append(1 if c == '#' else 0)
        result.append(row)
    return np.array(result)
print(letter('F'))
# Quelle est sa forme ? Combien de pixels sont allumés ? Indice : .shape et .sum()
print(letter('F').shape)
print(letter('F').sum())

# Écrire render(m), qui affiche une matrice avec █ pour les 1 et un espace pour les 0
def render(m):
    output = ''
    for row in m:
        for c in row:
            output += '█' if c == 1 else ' '
        output += '\n'
    print(output)

render(letter('F'))

# Écrire banner(text), qui colle les lettres côte à côte avec une colonne vide entre chacune. Indice : np.hstack colle des matrices qui ont le même nombre de lignes, et np.zeros((5, 1), dtype=int) est une colonne vide
def banner(text):
    m = []
    for c in text:
        m.append(letter(c))
        m.append(np.zeros((5, 1), dtype=int))
    return np.hstack(m[:-1])

# Les minuscules et les accents ne sont pas dans la police : écrire clean(text), qui passe le texte en majuscules et retire les accents. Indice : unicodedata.normalize('NFD', text) sépare chaque lettre de son accent (é devient e suivi d'un accent), il ne reste qu'à garder les caractères présents dans FONT
def clean(text):
    import unicodedata
    text = unicodedata.normalize('NFD', text.upper()) # Fié => Fie'
    result = ''
    for c in text:
        if c in FONT:
            result += c
    return result

# Afficher votre prénom. Quelle est la forme de sa matrice ?
render(banner(clean('Fiorella')))
print(banner(clean('Fiorella')).sum())
print(banner(clean('Fiorella')).shape)

# Comme le vrai figlet, choisir le texte depuis le terminal : python tp.py Zoé. Indice : après import sys, sys.argv est la liste des mots de la commande, ici ['tp.py', 'Zoé']. Prévoir un prénom par défaut si on n'en donne pas
import sys
firstname = sys.argv[1] if len(sys.argv) > 1 else 'Fiorella'

render(banner(clean(firstname)))

name = banner(clean(firstname))
# Le négatif : les pixels allumés s'éteignent et inversement
render(1 - name)
# Le miroir : le prénom lu dans un rétroviseur. Indice : le slicing [:, ::-1] ou np.flip
render(name[:, ::-1])
# Le zoom x2 : chaque pixel devient un carré de 2 x 2. Indice : np.repeat répète chaque ligne ou chaque colonne
render(np.repeat(np.repeat(name, 2, axis=0), 2, axis=1))
# Le cadre : une bordure vide d'un pixel, puis un cadre plein. Indice : np.pad(m, 1) ajoute une bordure de 0, et constant_values=1 une bordure de 1
render(np.pad(np.pad(name, 1), 1, constant_values=1))
# Le gras : on superpose le prénom et sa copie décalée d'une colonne vers la droite. Indice : np.pad pour décaler, np.maximum pour superposer
COLORS = {1: '\033[94m', 2: '\033[91m', 3: '\033[97m'} # bleu, rouge, blanc

def render_colors(m):
    for row in m:
        output = ''
        for c in row:
            output += COLORS[c] + '█\033[0m' if c else ' '
        print(output)

left = np.pad(name, ((0, 0), (0, 1)))   # l'original : une colonne vide à droite
right = np.pad(name, ((0, 0), (1, 0)))  # la copie décalée : une colonne vide à gauche
render_colors(left + 2 * right) # 0 = vide, 1 = gauche, 2 = droite, 3 = superposition

# Jusqu'ici, on a manipulé le tableau. Maintenant, on fait comme avec la maison du cours : chaque pixel allumé devient un point (x, y), on lui applique une matrice de transformation, puis on redessine.
# Attention au sens de l'axe vertical : dans une matrice, la ligne 0 est en haut, alors que sur un graphique, y = 0 est en bas. Pour un pixel à la ligne row d'une matrice de hauteur h, on prend donc y = h - 1 - row.

# Écrire to_points(m), qui renvoie une matrice 2 x N : une colonne (x, y) par pixel allumé, comme house dans le cours. Indice : np.nonzero(m) renvoie les lignes et les colonnes des pixels allumés, et np.vstack empile deux lignes. Tester sur letter('L')
def to_points(m):
    rows, cols = np.nonzero(m)
    h = m.shape[0]
    y = h - 1 - rows
    x = cols
    return np.vstack((x, y))

print(to_points(letter('F')))

# La fonction inverse est fournie : to_image arrondit les points, les décale pour que tout soit positif, puis rallume les pixels
def to_image(points):
    points = np.round(points).astype(int)
    points = points - points.min(axis=1, keepdims=True)  # tout dans le positif
    width, height = points.max(axis=1) + 1
    m = np.zeros((height, width), dtype=int)
    m[height - 1 - points[1], points[0]] = 1  # y vers le haut : on retourne vers les lignes
    return m

# Vérifier que to_image(to_points(name)) redonne bien name, avec np.array_equal
print(np.array_equal(to_image(to_points(name)), name))
# Écrire transform(m, M), qui applique la matrice M à tous les pixels de m. Elle tient en une ligne !
def transform(m, M):
    return to_image(M @ to_points(m))

# Appliquer les matrices du cours à votre prénom : shear, puis une version plus douce [[1, 0.5], [0, 1]]. Qu'obtient-on ?
shear = np.array([[1, 1], [0, 1]])
soft_shear = np.array([[1, 0.5], [0, 1]])
print("Shear:")
render(transform(name, shear))
print("Soft shear:")
render(transform(name, soft_shear))

# Avec mirror et rotation, vérifier qu'on retrouve name[:, ::-1] et np.rot90(name)
mirror = np.array([[-1, 0], [0, 1]])
rotation = np.array([[0, -1], [1, 0]])
print("Mirror:")
render(transform(name, mirror))
print("Rotation:")
render(transform(name, rotation))
render(np.rot90(name))
# rotation de 180 ?
render(transform(name, rotation @ rotation))
render(np.rot90(name, 2))
rotation2 = np.array([[-1, 0], [0, -1]])
print("Rotation 180:")
render(transform(name, rotation2))
# Appliquer stretch. Pourquoi le résultat a-t-il des trous, alors que le zoom de l'étape 3 n'en avait pas ?
render(transform(name, np.array([[2, 0], [0, 2]])))
# Car le zoom refait chaque pixel en un bloc de pixels, alors que le stretch étire les coordonnées, laissant des trous entre les pixels existants.
# Regarder la ligne du bas du prénom penché par shear : a-t-elle bougé ? Et les lignes horizontales, restent-elles horizontales ? Quel lien avec les vecteurs propres ? Vérifier avec shear @ [1, 0]
shear = np.array([[1, 1], [0, 1]])
render(transform(name, shear))
print(shear @ [1, 0])  # [1 0] : un pas à droite reste un pas à droite, donc l'horizontale garde sa direction (vecteur propre)
print(shear @ [0, 1])  # [1 1] : un pas en haut part aussi à droite, donc la verticale penche (pas un vecteur propre)


# Appliquer stretch, puis l'italique, en deux appels à transform
stretch = np.array([[2, 0], [0, 1]])
italic = np.array([[1, 0.5], [0, 1]])
render(transform(transform(name, stretch), italic))
# Faire la même chose en un seul appel, avec une seule matrice. Laquelle ? Indice : la partie « Enchaîner des transformations » du cours
render(transform(name, italic @ stretch))
# Comparer italic @ stretch et stretch @ italic. Est-ce le même résultat ?
render(transform(name, stretch @ italic))
render(transform(transform(name, italic), stretch))
# À vous : composer la plus belle bannière de votre prénom, en combinant les effets NumPy de l'étape 3 et les matrices de l'étape 4
COLORS = {1: '\033[91m', 2: '\033[94m', 3: '\033[97m'}  # ombre rouge, prénom bleu, cadre blanc

wide = np.repeat(name, 2, axis=1)  # élargir les lettres
slanted = transform(wide, shear)   # pencher

front = np.pad(slanted, ((0, 1), (0, 2)))   # le prénom
shadow = np.pad(slanted, ((1, 0), (2, 0)))  # sa copie, décalée en bas à droite
layers = np.maximum(2 * front, shadow)      # 1 = ombre, 2 = prénom, qui passe devant

final = np.pad(layers, ((1, 1), (3, 3)))         # une marge vide
final = np.pad(final, 1, constant_values=3)      # le cadre
render_colors(final)
