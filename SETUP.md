# Guide d'Installation (Setup)

Ce document décrit comment déployer l'architecture Data Warehouse E-commerce sur votre machine locale.

## Prérequis

Assurez-vous d'avoir installé sur votre machine :
1. **Docker et Docker Compose** (pour faire tourner PostgreSQL et Airflow).
2. **Python 3.9+** (pour exécuter le script de génération de données en local).
3. **Git** pour le versionnage.

## 🚀 Méthode 1 : Démarrage Magique Automatisé

La façon la plus simple de lancer le projet est d'utiliser le script `quickstart`.

```bash
chmod +x scripts/quickstart.sh
./scripts/quickstart.sh
```

Ce script va automatiquement :
1. Construire et lancer les conteneurs Docker (Postgres + Airflow).
2. Attendre que la base de données soit prête.
3. Créer un environnement virtuel Python et installer les dépendances (`requirements.txt`).
4. Exécuter le script `generate_seed_data.py` pour générer les données (clients, produits, commandes) et les injecter dans Postgres.
5. Lancer `dbt run` et `dbt test` pour construire le Data Warehouse.

## 🛠 Méthode 2 : Installation Manuelle Pas à Pas

Si vous souhaitez comprendre chaque étape ou si le script quickstart échoue, voici la marche à suivre manuelle.

### Étape 1 : Démarrer l'infrastructure

Lancer les conteneurs PostgreSQL et Airflow en arrière-plan :

```bash
docker-compose up -d
```
*Note : PostgreSQL sera accessible sur `localhost:5432`.*
*Interface Airflow accessible sur `http://localhost:8080` (identifiant: admin / mot de passe: admin).*

### Étape 2 : Préparer l'environnement Python

Créez un environnement virtuel et installez les dépendances nécessaires pour générer la donnée de test et exécuter dbt localement (Airflow a ses propres dépendances dans Docker).

```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\\Scripts\\activate
pip install -r requirements.txt
```

### Étape 3 : Générer les données brutes

Exécutez le script d'insertion de données :

```bash
python scripts/generate_seed_data.py
```
*Ce script va prendre quelques instants pour créer ~10k clients, 500 produits et ~50k commandes aléatoires, les formater via pandas, et les insérer (via `to_sql`) dans le schéma `raw` de la base.*

### Étape 4 : Exécuter les transformations dbt

Rendez-vous dans le répertoire dbt et lancez les transformations :

```bash
cd dbt
dbt deps     # Installe les packages potentiels (si ajoutés plus tard)
dbt run      # Compile et exécute les modèles (Staging -> Marts)
dbt test     # Exécute les tests de qualité (not_null, unique, etc.)
```

### Étape 5 : Orchestration avec Airflow

Le DAG Airflow `ecommerce_etl_dag.py` est déjà configuré dans le dossier `airflow/dags`.
1. Rendez-vous sur `http://localhost:8080`
2. Connectez-vous avec `admin` / `admin`.
3. Activez le DAG `ecommerce_daily_etl`.
4. Lancez "Trigger DAG" pour voir les tâches s'exécuter dans le graphe (Génération de données -> Tests qualité dbt -> Run dbt).

## Nettoyage (Teardown)

Pour arrêter et supprimer toutes les données :

```bash
docker-compose down -v
```
*(Le tag `-v` supprimera le volume de la base de données persistée, ce qui effacera toutes vos données test).*
