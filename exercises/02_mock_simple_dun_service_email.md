# Exercice 2 — Mock simple d'un service email

## Fichier de départ
`app/domain/users.py`

## Travail demandé
Écrire des tests pour vérifier que `create_user(...)` :
1. appelle le service email
2. n'appelle le service email qu'une seule fois
3. envoie le bon email
4. retourne bien l'utilisateur

## Contraintes
- utiliser `MagicMock`
- ne pas envoyer de vrai mail

## Fichier conseillé
`tests/test_02_mock_email.py`
