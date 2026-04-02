# Exercice 3 — Mock avec erreur simulée

## Fichier de départ
`app/domain/users.py`

## Travail demandé
Tester `notify(...)` en simulant une erreur avec :
```python
mock.side_effect = Exception("SMTP down")
```

## À faire
1. observer le comportement actuel
2. décider si l'erreur doit remonter ou être gérée
3. écrire le test correspondant
