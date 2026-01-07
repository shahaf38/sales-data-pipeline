import os
from init_db import init_db
from load_data import load_from_urls
from analyses import run_analyses_and_store

def main():
    db_path = os.getenv("DB_PATH", "/data/sales.db")

    url_magasins = os.environ["URL_MAGASINS"]
    url_produits = os.environ["URL_PRODUITS"]
    url_ventes = os.environ["URL_VENTES"]

    init_db(db_path)
    load_from_urls(db_path, url_magasins, url_produits, url_ventes)

    print("Data loaded OK")
    
    run_analyses_and_store(db_path)
    print("Pipeline finished OK")

if __name__ == "__main__":
    main()

