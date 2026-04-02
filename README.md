# OrderFlow — Environnement d'exercices (Mocks / Contrat / TestContainers MySQL)

Projet pédagogique prêt à déposer sur GitHub pour entraîner les étudiants sur :
- les **mocks** avec `unittest.mock.MagicMock`
- le **testing de contrat** (version simplifiée, centrée sur le format d'échange consumer/provider)
- les **tests d'intégration** avec **TestContainers + MySQL**

## Pré-requis
- Python 3.11+
- Docker Desktop démarré (obligatoire pour les exercices TestContainers)
- Git
- phpMyAdmin / MySQL local facultatif pour la culture BDD, mais **les exercices TestContainers utilisent un MySQL jetable dans Docker**

## Installation

### 1) Cloner le dépôt
```bash
git clone <URL_DU_REPO>
cd orderflow-testing-mysql
```

### 2) Créer l'environnement virtuel
#### Windows PowerShell
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

#### Windows CMD
```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

#### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4) Lancer les tests de démonstration
```bash
pytest
```

> Les tests fournis passent déjà. Les étudiants écrivent ensuite **leurs propres tests** dans `tests/`.

## Structure du projet
```text
app/
  domain/        logique métier simple
  services/      dépendances externes simulées
  contracts/     contrat JSON de l'API stock
  db/            accès MySQL
tests/
  examples/      tests d'exemple déjà fonctionnels
exercises/
  10 fiches d'exercices à faire
```

## Ordre conseillé
1. Exercices 1 à 5 → mocks
2. Exercices 6 à 8 → contrat
3. Exercices 9 à 10 → TestContainers MySQL

## Commandes utiles
Lancer tous les tests :
```bash
pytest -q
```

Lancer seulement les exemples :
```bash
pytest tests/examples -q
```

Lancer un seul fichier :
```bash
pytest tests/examples/test_09_mysql_container_example.py -q -s
```

## Important
- Les exercices **9 et 10** nécessitent **Docker**.
- Le testing de contrat ici est volontairement **simplifié** pour rester pédagogique et léger à installer.  
  On travaille la notion **consumer/provider + breaking change + contrat JSON attendu**.

## Livrables attendus des étudiants
- leurs fichiers de tests dans `tests/`
- éventuellement un `analysis.md` avec :
  - quand utiliser un mock
  - quand utiliser un contrat
  - quand utiliser TestContainers
  - avantages / limites
