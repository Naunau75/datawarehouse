#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

echo "=========================================="
echo "🚀 Démarrage du projet E-Commerce DW..."
echo "=========================================="

echo "1️⃣  Lancement de l'infrastructure Docker (PostgreSQL & Airflow)..."
docker-compose up -d

echo "⏳ Attente du démarrage de PostgreSQL..."
# Wait for postgres to be ready on port 5432
while ! nc -z localhost 5432; do   
  sleep 1 
done
sleep 5 # Additional sleep to ensure init scripts have run

echo "2️⃣  Préparation de l'environnement Python local..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt

echo "3️⃣  Génération des données brutes (Seed Data) et injection dans PostgreSQL..."
export DB_HOST=localhost
python scripts/generate_seed_data.py

echo "4️⃣  Construction du Data Warehouse avec dbt..."
cd dbt
# Using local environment
export DBT_HOST=localhost
dbt deps
dbt run --profiles-dir .
dbt test --profiles-dir .
cd ..

echo "=========================================="
echo "✅ Installation terminée avec succès !"
echo "=========================================="
echo "👉 Base de Données : localhost:5432 (admin/password) via pgAdmin ou DBeaver"
echo "👉 Airflow Web UI : http://localhost:8080 (admin/admin)"
echo ""
echo "Pour rejouer le run dbt, utilisez :"
echo "source venv/bin/activate && cd dbt && dbt run --profiles-dir ."
