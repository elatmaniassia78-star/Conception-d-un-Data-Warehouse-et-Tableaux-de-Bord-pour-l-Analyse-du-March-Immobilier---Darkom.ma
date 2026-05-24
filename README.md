# 🏠 Data Warehouse & Tableaux de Bord — Marché Immobilier Marocain (Darkom.ma)

> Conception d'un pipeline de données complet pour l'analyse du marché immobilier au Maroc, depuis la collecte des annonces jusqu'aux tableaux de bord Power BI.

---

## 📋 Description du projet

Ce projet met en place une architecture **Data Warehouse** (entrepôt de données) pour analyser les annonces immobilières publiées sur **Darkom.ma**. Il couvre l'intégralité du pipeline ETL :

1. **Staging** — Chargement brut des données CSV vers PostgreSQL
2. **Cleaning** — Nettoyage et transformation des données (Jupyter Notebook)
3. **Warehouse** — Modélisation en étoile (schéma BI) avec tables de dimensions et table de faits
4. **Visualisation** — Tableaux de bord interactifs via **Power BI** (`.pbix`)

---

## 🗂️ Structure du projet

```
├── data/
│   └── darkom-annonces-*.csv        # Données brutes (~1 500 annonces)
├── clean/
│   ├── clean_data.ipynb             # Notebook de nettoyage des données
│   └── darkom_annonces_clean.csv    # Données nettoyées (export intermédiaire)
├── staging/
│   └── load_staging.py              # Chargement vers le schéma staging (PostgreSQL)
├── warehouse/
│   ├── schema_bi.py                 # Création du schéma bi_schema
│   └── load_dwh.py                  # Génération et chargement des dimensions + faits
├── darkom_dwh.pbix                  # Rapport Power BI
├── main.py                          # Orchestrateur du pipeline complet
├── requirements.txt                 # Dépendances Python
└── .gitignore
```

---

## 🏗️ Architecture du Data Warehouse

Le schéma BI adopte un **modèle en étoile** avec les tables suivantes :

### Dimensions
| Table | Clé | Attributs |
|---|---|---|
| `dim_localisation` | `localisation_id` | `ville`, `quartier` |
| `dim_bien` | `bien_id` | `type_bien`, `transaction` |
| `dim_date` | `date_id` | `date_publication`, `annee`, `mois`, `trimestre` |

### Table de faits
| Table | Mesures |
|---|---|
| `fait_annonces` | `prix`, `surface`, `prix_m2`, `nb_chambres`, `nb_salles_bain`, `age_bien` |

---

## 📊 Données sources

Les données proviennent du scraping de **Darkom.ma** et contiennent environ **1 500 annonces immobilières** avec les champs suivants :

`annonce_id` · `date_publication` · `titre` · `ville` · `quartier` · `type_bien` · `transaction` · `prix` · `surface` · `nb_chambres` · `nb_salles_bain` · `etage` · `annee_construction`

---

## ⚙️ Prérequis

- **Python** 3.8+
- **PostgreSQL** (base de données locale ou distante)
- **Jupyter Notebook** (pour l'étape de nettoyage)
- **Power BI Desktop** (pour ouvrir le fichier `.pbix`)

---

## 🚀 Installation et exécution

### 1. Cloner le dépôt

```bash
git clone https://github.com/<votre-utilisateur>/<votre-repo>.git
cd <votre-repo>
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Configurer les variables d'environnement

Créer un fichier `.env` à la racine du projet :

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=darkom_db
DB_USER=votre_utilisateur
DB_PASSWORD=votre_mot_de_passe
```

### 4. Préparer la base de données

Assurez-vous que la base de données PostgreSQL est démarrée et que les schémas nécessaires (`staging`, `clean`, `bi_schema`) sont accessibles.

### 5. Lancer le pipeline complet

```bash
python main.py
```

Le pipeline exécute automatiquement les étapes dans l'ordre :

```
staging/load_staging.py  →  clean/clean_data.ipynb  →  warehouse/schema_bi.py  →  warehouse/load_dwh.py
```

---

## 📈 Tableaux de bord Power BI

Le fichier `darkom_dwh.pbix` contient les visualisations suivantes (connectées au Data Warehouse PostgreSQL) :

- Répartition des annonces par **ville** et **quartier**
- Évolution des **prix** dans le temps
- Comparaison **vente vs location**
- Distribution par **type de bien**
- Analyse du **prix au m²**

---

## 🛠️ Stack technique

| Composant | Technologie |
|---|---|
| Langage | Python 3 |
| Base de données | PostgreSQL |
| ORM / Connecteur | SQLAlchemy, psycopg2 |
| Traitement des données | Pandas, NumPy |
| Nettoyage | Jupyter Notebook |
| Visualisation | Power BI Desktop |
| Variables d'environnement | python-dotenv |

---

## 📁 Fichiers ignorés (`.gitignore`)

Le fichier `.env` contenant les identifiants de connexion est exclu du dépôt. Ne jamais committer de credentials en clair.

---

## 👤 Auteur

Projet réalisé dans le cadre d'une étude du marché immobilier marocain via les données de **Darkom.ma**.
