# Projet E-Commerce : Data Warehouse End-to-End

Ce projet démontre la construction complète d'une infrastructure Data Warehouse locale pour une plateforme e-commerce. Il couvre toutes les étapes du cycle de vie de la donnée : de la génération des données brutes jusqu'aux tables analytiques (marts) prêtes à être visualisées.

## 🎯 Objectif du Projet

L'objectif est de mettre en place un **Modern Data Stack** complet en local, démontrant des compétences en ingénierie des données, modélisation et orchestration :
- **Extraction & Load (EL)** : Scripts Python pour générer et charger des données synthétiques dans une base PostgreSQL.
- **Transformation (T)** : Modélisation en étoile et transformations complexes (ex: SCD Type 2) avec dbt.
- **Orchestration** : Automatisation des flux de données avec Apache Airflow.

## 📊 Volume de Données (Mock)
Le projet simule l'activité d'une boutique en ligne avec :
- **10 000** clients (évolutifs)
- **500** produits répartis dans 5 catégories
- **~50 000** commandes historiques pour accélérer les temps de build lors de démonstrations.

## 🛠️ Stack Technologique

| Composant | Outil | Rôle |
|---|---|---|
| **Base de Données / DW** | PostgreSQL | Stockage des données brutes (raw) et analytiques (marts) |
| **Transformation** | dbt (Data Build Tool) | Transformation de la donnée (Raw -> Staging -> Marts), Tests et Qualité |
| **Orchestration** | Apache Airflow | Planification et exécution du pipeline ETL complet |
| **Génération de Données** | Python (Faker, Pandas) | Création des jeux de test réalistes |
| **Infrastructure** | Docker Compose | Conteneurisation de la stack complète pour un déploiement facile |

## 🏗️ Architecture des Données

1. **Couche `raw`** : Données brutes directement ingestées (customers, products, orders, order_items).
2. **Couche `staging` (via dbt)** : Vues nettoyées, standardisation des types et nommages.
3. **Couche `marts` (via dbt)** :
   - *Dimensions* : `dim_customers` (SCD Type 2), `dim_products`, `dim_date`
   - *Faits* : `fact_orders` (agrégation commandes), `fact_order_items` (grains ligne de commande).

## 🚀 Démarrage Rapide

Pour tout lancer en 5 minutes :
1. Clonez ce dépôt.
2. Consultez le fichier **[SETUP.md](SETUP.md)** pour les instructions d'installation détaillées ou exécutez directement le script magique :
   ```bash
   bash scripts/quickstart.sh
   ```

## 📁 Structure du Dépôt

```plaintext
.
├── README.md               # Ce fichier
├── SETUP.md                # Guide d'installation complet
├── docs/                   # Documentation technique détaillée
├── docker-compose.yml      # Configuration de l'infrastructure
├── sql/                    # Scripts d'initialisation de la BDD
├── scripts/                # Scripts Python (Faker) et bash utilitaires
├── dbt/                    # Projet dbt (modèles, tests, config)
└── airflow/                # Configuration et DAGs Airflow
```
