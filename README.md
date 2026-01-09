# TP Docker Mastery - Mahe

Ce projet contient une infrastructure Docker composée de :
* **Backend** : Mon application API
* **Frontend/Proxy** : Serveur Nginx (Port 8082)
* **Base de données** : PostgreSQL

## Comment lancer le projet
1. Assurez-vous d'avoir un fichier `.env` avec les variables de connexion.
2. Lancez l'infrastructure :
   ```bash
   docker compose up -d
