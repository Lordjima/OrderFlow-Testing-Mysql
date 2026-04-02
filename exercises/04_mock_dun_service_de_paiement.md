# Exercice 4 — Mock d'un service de paiement

## Fichier de départ
`app/domain/orders.py`

## Travail demandé
Écrire des tests pour vérifier que `checkout(...)` :
1. appelle `pay()` avec le bon montant
2. retourne l'identifiant de paiement
3. gère correctement un cas d'erreur

## Fichier conseillé
`tests/test_04_mock_payment.py`
