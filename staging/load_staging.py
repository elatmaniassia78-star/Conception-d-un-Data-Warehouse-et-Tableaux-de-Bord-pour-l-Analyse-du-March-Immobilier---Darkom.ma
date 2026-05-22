import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# Charger variables .env
load_dotenv()

# Connexion DB
engine = create_engine(
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

# 📌 CHEMIN CORRIGÉ (important)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
csv_path = os.path.join(BASE_DIR, "data", "darkom_annonces.csv")

# Lire CSV
df = pd.read_csv(r"C:\Users\user\Desktop\darkom_pipeline\data\darkom-annonces-6a0a532a16460470060059.csv")

# Charger vers staging
df.to_sql(
    "annonces_raw",
    engine,
    schema="staging",
    if_exists="replace",
    index=False
)

print("STAGING OK")