import sqlite3
from datetime import datetime


SQL_CA_TOTAL = """
SELECT ROUND(SUM(v.quantite * p.prix), 2) AS ca_total
FROM ventes v
JOIN produits p ON p.id_produit_ref = v.id_produit_ref;
"""

SQL_CA_PAR_PRODUIT = """
SELECT p.id_produit_ref,
       p.nom,
       ROUND(SUM(v.quantite * p.prix), 2) AS ca
FROM ventes v
JOIN produits p ON p.id_produit_ref = v.id_produit_ref
GROUP BY p.id_produit_ref, p.nom
ORDER BY ca DESC;
"""

SQL_CA_PAR_VILLE = """
SELECT m.ville,
       ROUND(SUM(v.quantite * p.prix), 2) AS ca
FROM ventes v
JOIN produits p ON p.id_produit_ref = v.id_produit_ref
JOIN magasins m ON m.id_magasin = v.id_magasin
GROUP BY m.ville
ORDER BY ca DESC;
"""


def run_analyses_and_store(db_path: str) -> None:
    run_ts = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    conn = sqlite3.connect(db_path)
    try:
        cur = conn.cursor()

        # 1) CA total
        ca_total = cur.execute(SQL_CA_TOTAL).fetchone()[0] or 0.0
        cur.execute(
            """
            INSERT INTO analysis_results(run_ts, analysis_name, group_key, metric_value, unit)
            VALUES (?, ?, ?, ?, ?)
            """,
            (run_ts, "ca_total", None, float(ca_total), "EUR")
        )

        # 2) CA par produit
        for ref, nom, ca in cur.execute(SQL_CA_PAR_PRODUIT).fetchall():
            cur.execute(
                """
                INSERT INTO analysis_results(run_ts, analysis_name, group_key, metric_value, unit)
                VALUES (?, ?, ?, ?, ?)
                """,
                (run_ts, "ca_par_produit", f"{ref} - {nom}", float(ca), "EUR")
            )

        # 3) CA par ville
        for ville, ca in cur.execute(SQL_CA_PAR_VILLE).fetchall():
            cur.execute(
                """
                INSERT INTO analysis_results(run_ts, analysis_name, group_key, metric_value, unit)
                VALUES (?, ?, ?, ?, ?)
                """,
                (run_ts, "ca_par_ville", ville, float(ca), "EUR")
            )

        conn.commit()
    finally:
        conn.close()
