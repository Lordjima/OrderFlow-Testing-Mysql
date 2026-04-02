# Exercice 9 — Test MySQL réel avec TestContainers

## Fichier de départ
`app/db/user_repository.py`

## Travail demandé
Écrire un test avec `MySqlContainer` qui :
1. démarre un MySQL temporaire
2. se connecte avec `mysql.connector`
3. crée la table `users`
4. insère `"Alice"`
5. relit les données
6. vérifie que `"Alice"` est bien présente

## Fichier conseillé
`tests/test_09_mysql_container.py`

## Important
Docker doit être démarré.
