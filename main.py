import subprocess
import os
import sys

def run(script):
    # Vérifier si le fichier est un Notebook Jupyter (.ipynb)
    if script.endswith(".ipynb"):
        print(f"🔄 Exécution du notebook {script} via nbconvert...")
        # Commande industrielle pour exécuter un notebook cellule par cellule
        result = subprocess.run([
            "jupyter", "nbconvert", 
            "--to", "notebook", 
            "--execute", 
            "--inplace",  # Garde l'exécution dans le même fichier
            script
        ])
    else:
        # Exécution normale pour les fichiers .py
        print(f"🏃 Exécution du script {script}...")
        result = subprocess.run(["python", script])
        
    if result.returncode != 0:
        print(f"❌ Erreur dans {script}")
        sys.exit(1)

print("START PIPELINE")

run("staging/load_staging.py")
run("clean/clean_data.ipynb")  # Ghadi t-khdem daba 100% sans erreur !
run("warehouse/schema_bi.py")
run("warehouse/load_dwh.py")

print("🎉 PIPELINE SUCCESS")