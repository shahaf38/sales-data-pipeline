-- A) Chiffre d'affaires total
SELECT ROUND(SUM(v.quantite * p.prix), 2) AS ca_total
FROM ventes v
JOIN produits p ON p.id_produit_ref = v.id_produit_ref;

-- B) Ventes / CA par produit
SELECT p.id_produit_ref,
       p.nom,
       ROUND(SUM(v.quantite * p.prix), 2) AS ca
FROM ventes v
JOIN produits p ON p.id_produit_ref = v.id_produit_ref
GROUP BY p.id_produit_ref, p.nom
ORDER BY ca DESC;

-- C) Ventes / CA par ville (région simplifiée = ville)
SELECT m.ville,
       ROUND(SUM(v.quantite * p.prix), 2) AS ca
FROM ventes v
JOIN produits p ON p.id_produit_ref = v.id_produit_ref
JOIN magasins m ON m.id_magasin = v.id_magasin
GROUP BY m.ville
ORDER BY ca DESC;