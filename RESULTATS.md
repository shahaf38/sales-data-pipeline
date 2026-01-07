# Résultats d'analyse des ventes

## Données chargées
- magasins : 7
- produits : 5
- ventes : 30

## A) Chiffre d'affaires total
Le chiffre d'affaires total sur la période analysée est de **5 268,78 EUR**.

## B) Chiffre d'affaires par produit
- Produit D (REF004) : 1 679,79 EUR
- Produit E (REF005) : 1 399,65 EUR
- Produit A (REF001) : 1 199,76 EUR
- Produit B (REF002) : 539,73 EUR
- Produit C (REF003) : 449,85 EUR

## C) Chiffre d'affaires par ville
- Lyon : 1 059,79 EUR
- Marseille : 1 009,73 EUR
- Bordeaux : 829,81 EUR
- Paris : 799,80 EUR
- Nantes : 739,83 EUR
- Strasbourg : 579,89 EUR
- Lille : 249,93 EUR

## Stockage des résultats
Les résultats d'analyse sont stockés dans la base de données SQLite,
dans la table `analysis_results`, afin de conserver un historique des KPI
par date d'exécution du pipeline.
