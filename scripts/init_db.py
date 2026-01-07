import os
import sqlite3

SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS magasins (
  id_magasin INTEGER PRIMARY KEY,
  ville TEXT NOT NULL,
  nb_salaries INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS produits (
  id_produit_ref TEXT PRIMARY KEY,
  nom TEXT NOT NULL,
  prix REAL NOT NULL,
  stock INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS ventes (
  date_vente TEXT NOT NULL,
  id_produit_ref TEXT NOT NULL,
  id_magasin INTEGER NOT NULL,
  quantite INTEGER NOT NULL,
  FOREIGN KEY(id_produit_ref) REFERENCES produits(id_produit_ref),
  FOREIGN KEY(id_magasin) REFERENCES magasins(id_magasin),
  UNIQUE(date_vente, id_produit_ref, id_magasin)
);

CREATE TABLE IF NOT EXISTS analysis_results (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  run_ts TEXT NOT NULL,
  analysis_name TEXT NOT NULL,
  group_key TEXT,
  metric_value REAL NOT NULL,
  unit TEXT
);
"""

def init_db(db_path: str) -> None:
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(SCHEMA_SQL)
        conn.commit()
    finally:
        conn.close()
