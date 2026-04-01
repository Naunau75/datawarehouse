import sys
import os
import platform

def test_venv():
    print("--- 🔬 Test de l'environnement virtuel Python ---")
    
    # 1. Infos de base
    print(f"Python Version: {platform.python_version()}")
    print(f"Python Exécutable: {sys.executable}")
    
    # 2. Vérification s'il s'agit d'un environnement virtuel
    # S'il n'y a pas d'environnement virtuel, sys.prefix et sys.base_prefix sont identiques
    is_venv = sys.prefix != sys.base_prefix
    print(f"Environnement Virtuel Détecté: {'✅ OUI' if is_venv else '❌ NON'}")
    
    if is_venv:
        print(f"Venv Prefix: {sys.prefix}")
    
    # 3. Test de l'importation de packages listés dans requirements.txt
    packages = ["pandas", "dbt.core", "faker", "psycopg2"]
    print("\n--- 📦 Test des imports de bibliothèques ---")
    
    for pkg in packages:
        try:
            if pkg == "dbt.core":
                import dbt.core as dbt
                version = "Vérifié"
            else:
                module = __import__(pkg)
                version = getattr(module, "__version__", "Vérifié")
            print(f"✅ {pkg.capitalize()}: Import Réussi (version: {version})")
        except ImportError:
            print(f"❌ {pkg.capitalize()}: Non trouvé (Probablement pas installé)")

    print("\n--- 🏁 Fin du test ---")

if __name__ == "__main__":
    test_venv()
