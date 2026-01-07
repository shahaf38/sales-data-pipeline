import io
import sqlite3
import requests
import pandas as pd


def fetch_csv(url: str) -> pd.DataFrame:
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    r.encoding = "utf-8"   # חשוב לגוגל שיטס
    return pd.read_csv(io.StringIO(r.text))


def load_from_urls(db_path: str, url_magasins: str, url_produits: str, url_ventes: str) -> None:
    # --- download ---
    magasins = fetch_csv(url_magasins)
    produits = fetch_csv(url_produits)
    ventes = fetch_csv(url_ventes)

    # --- (small) sanity prints to help us verify mapping once ---
    print("magasins columns:", list(magasins.columns))
    print("produits columns:", list(produits.columns))
    print("ventes columns:", list(ventes.columns))

    # --- rename columns to DB schema ---
    magasins = magasins.rename(columns={
        "ID Magasin": "id_magasin",
        "Ville": "ville",
        "Nombre de salariés": "nb_salaries",
    })

    produits = produits.rename(columns={
        "ID Référence produit": "id_produit_ref",
        "Nom": "nom",
        "Prix": "prix",
        "Stock": "stock",
    })

    ventes = ventes.rename(columns={
        "Date": "date_vente",
        "ID Référence produit": "id_produit_ref",
        "ID Magasin": "id_magasin",
        "Quantité": "quantite",
    })

    conn = sqlite3.connect(db_path)
    try:
        # magasins: idempotent insert
        conn.executemany(
            """
            INSERT OR IGNORE INTO magasins(id_magasin, ville, nb_salaries)
            VALUES (?, ?, ?)
            """,
            magasins[["id_magasin", "ville", "nb_salaries"]].itertuples(index=False, name=None)
        )

        # produits: idempotent insert
        conn.executemany(
            """
            INSERT OR IGNORE INTO produits(id_produit_ref, nom, prix, stock)
            VALUES (?, ?, ?, ?)
            """,
            produits[["id_produit_ref", "nom", "prix", "stock"]].itertuples(index=False, name=None)
        )

        # ventes: prevent duplicates using UNIQUE + INSERT OR IGNORE
        conn.executemany(
            """
            INSERT OR IGNORE INTO ventes(date_vente, id_produit_ref, id_magasin, quantite)
            VALUES (?, ?, ?, ?)
            """,
            ventes[["date_vente", "id_produit_ref", "id_magasin", "quantite"]]
            .itertuples(index=False, name=None)
        )

        conn.commit()
    finally:
        conn.close()
