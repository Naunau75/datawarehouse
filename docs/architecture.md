# Architecture Technique du Data Warehouse

Ce document détaille l'architecture des données, de l'ingestion à la restitution, du projet E-commerce.

## 1. Flux de la Donnée (Pipeline ELT)

L'architecture suit un modèle ELT (Extract, Load, Transform) :
1. **Source / Extract** : Simulation d'une activité e-commerce (via Python + Faker). La donnée représente l'état d'un ERP ou CMS (Clients, Catalogue, Transactions).
2. **Load** : Les données simulées sont chargées brutalement (en mode "append" ou "replace") dans la base PostgreSQL dans un schéma réservé nommé `raw`.
3. **Transform (dbt)** : dbt prend ensuite le relais pour normaliser, tester, et agréger ces données dans PostgreSQL.

## 2. Modélisation Conceptuelle (Marts)

Le socle du projet est la modélisation en étoile ("Star Schema") des marts finaux, ce qui facilite la BI et les requêtes analytiques en lecture.

### Dimensions (Contexte)
1. **`dim_customers`** : Contient toutes les informations clients.
   - *Technique clé* : Utilisation du Slowly Changing Dimension **(SCD) Type 2**. Si un client change d'adresse ou de tranche d'âge, une nouvelle ligne est insérée avec des dates de validité (`valid_from`, `valid_to`, `is_current_record`).
2. **`dim_products`** : Le catalogue produit consolidé.
3. **`dim_date`** : Dimension calendaire permettant des filtres simples sans utiliser de fonctions de date.

### Faits (Mesures)
1. **`fact_orders`** (Grain : La commande). Regroupe le montant total, le statut de la commande et la clé client. Utile pour les calculs de CA par jour.
2. **`fact_order_items`** (Grain : La ligne de panier). Chaque produit acheté dans chaque commande. Utile pour calculer la popularité des produits et la marge bénéficiaire.

## 3. Topologie des schémas de la base de données PostgreSQL

Le moteur de Base de données (PostgreSQL) contient la donnée sous 3 schémas distincts :
- **`raw`** : Couche d'atterrissage. Données "sales", sans formats définitifs, noms de colonnes issus des systèmes sources potentiellement cryptiques.
- **`staging`** : (Créé par dbt) Couche intermédiaire. Modèles unitaires sans jointures (un modèle par table brute). C'est là que l'on renomme, cast (types), et gère les valeurs nulles.
- **`marts`** : (Créé par dbt) Couche de consommation ("Business Layer"). Les dimensions, les faits et l'historisation des données selon le Star Schema.

## 4. Orchestration avec Airflow

Le projet s'appuie sur Apache Airflow pour définir les dépendances d'exécution (DAG).
Le flux quotidien programmé (`ecommerce_daily_etl`) :
- `task_generate_data` : Simule un batch quotidien d'ingestion système source.
- `task_dbt_run` : Exécute `dbt run` sur l'environnement.
- `task_dbt_test` : S'assure de l'intégrité de la chaine produite par dbt.

Si `task_dbt_test` échoue lors d'un test not_null sur une OrderId fraîchement calculée, le système s'arrête en alerte, évitant de propager de la mauvaise donnée dans les dashboards finaux de la BI.
