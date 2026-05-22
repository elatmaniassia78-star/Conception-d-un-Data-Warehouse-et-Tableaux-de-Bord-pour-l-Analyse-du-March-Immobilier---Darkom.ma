import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv


# 1. CHARGEMENT DES VARIABLES D'ENVIRONNEMENT

load_dotenv()

# Connexion à la base de données PostgreSQL
engine = create_engine(
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)


# 2. LECTURE DES DONNÉES NETTOYÉES (CLEAN LAYER)

query = "SELECT * FROM clean.annonces_clean"
df = pd.read_sql(query, engine)

if df.empty:
    raise Exception("❌ La table clean.annonces_clean est vide")

print("📊 Données clean chargées avec succès")



# 3. NETTOYAGE ET SÉCURISATION DU SCHÉMA (DROP & REPLACE AUTOMATIC)

with engine.begin() as connection:
    print("🧹 Nettoyage complet des anciennes structures...")
    # On supprime proprement s'ils existent pour recréer à partir de Pandas direct
    connection.execute(text('DROP TABLE IF EXISTS bi_schema.fait_annonces CASCADE;'))
    connection.execute(text('DROP TABLE IF EXISTS bi_schema.fact_annonces CASCADE;'))
    connection.execute(text('DROP TABLE IF EXISTS bi_schema."Fait_Annonces" CASCADE;'))
    connection.execute(text('DROP TABLE IF EXISTS bi_schema.dim_localisation CASCADE;'))
    connection.execute(text('DROP TABLE IF EXISTS bi_schema.dim_bien CASCADE;'))
    connection.execute(text('DROP TABLE IF EXISTS bi_schema.dim_date CASCADE;'))



# 4. GÉNÉRATION ET CHARGEMENT DES DIMENSIONS


# --- 📍 DIMENSION LOCALISATION ---
dim_localisation = df[["ville", "quartier"]].drop_duplicates().reset_index(drop=True)
dim_localisation["localisation_id"] = dim_localisation.index + 1

# if_exists='replace' + chunksize pour forcer Pandas à créer la structure nqiqa
dim_localisation.to_sql(
    "dim_localisation",
    engine,
    schema="bi_schema",
    if_exists="replace",
    index=False,
    chunksize=500
)
print("📍 Dimension localisation chargée avec succès !")


# --- 🏠 DIMENSION BIEN IMMOBILIER ---
dim_bien = df[["type_bien", "transaction"]].drop_duplicates().reset_index(drop=True)
dim_bien["bien_id"] = dim_bien.index + 1

dim_bien.to_sql(
    "dim_bien",
    engine,
    schema="bi_schema",
    if_exists="replace",
    index=False,
    chunksize=500
)
print("🏠 Dimension bien chargée avec succès !")


# --- 📅 DIMENSION DATE ---
df["date_publication"] = pd.to_datetime(df["date_publication"])
df_dates = df[["date_publication"]].drop_duplicates().dropna()

dim_date = pd.DataFrame()
dim_date["date_id"] = df_dates["date_publication"].dt.strftime("%Y%m%d").astype(int)
dim_date["date_publication"] = df_dates["date_publication"].dt.date
dim_date["annee"] = df_dates["date_publication"].dt.year
dim_date["mois"] = df_dates["date_publication"].dt.month
dim_date["trimestre"] = df_dates["date_publication"].dt.quarter

dim_date = dim_date.drop_duplicates(subset=["date_id"]).sort_values("date_id")

dim_date.to_sql(
    "dim_date",
    engine,
    schema="bi_schema",
    if_exists="replace",
    index=False,
    chunksize=500
)
print("📅 Dimension date chargée avec succès !")


# 5. MAPPING ET JOINTURES POUR LA TABLE DE FAITS

print("🔗 Liaison de la table de faits avec les dimensions (Mapping IDs)...")

df_fact = df.copy()

df_fact['annonce_id'] = df_fact['annonce_id'].str.extract(r'(\d+)').astype(int)
df_fact = pd.merge(df_fact, dim_localisation, on=["ville", "quartier"], how="left")
df_fact = pd.merge(df_fact, dim_bien, on=["type_bien", "transaction"], how="left")
df_fact['date_id'] = df_fact['date_publication'].dt.strftime("%Y%m%d").astype(int)


# 6. CHARGEMENT DE LA TABLE DE FAITS

fait_annonces = df_fact[[
    "annonce_id",
    "date_id",
    "localisation_id",
    "bien_id",
    "prix",
    "surface",
    "prix_m2",
    "nb_chambres",
    "nb_salles_bain",
    "age_bien"
]]

# Création dynamique de la table de faits pour éviter le bug "UndefinedTable"
fait_annonces.to_sql(
    "fait_annonces",
    engine,
    schema="bi_schema",
    if_exists="replace",
    index=False,
    chunksize=500
)

print("📊 Table de faits chargée avec succès avec toutes ses relations !")
print("🚀 DATA WAREHOUSE CHARGÉ AVEC SUCCÈS")