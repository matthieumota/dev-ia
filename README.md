# Python

Chaque dossier est un module du cours, avec son propre environnement virtuel.

## Installation

Dans le dossier du module (ex : `poo`) :

```bash
cd poo
python -m venv .venv
```

Activer le venv :

```bash
# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

Pour quitter le venv : `deactivate`.
