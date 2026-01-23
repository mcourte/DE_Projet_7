# Projet 7 : Analyse des Logements Airbnb (Paris & Lyon)

Ce projet est une solution de Data Engineering permettant d'extraire, transformer et visualiser les données de location courte durée. Il automatise le passage de données non structurées (MongoDB/JSON) vers un format analytique optimisé pour la Business Intelligence (Tableau Cloud).

## 🚀 Fonctionnalités du Pipeline (ETL)
* **Extraction** : Récupération des données brutes depuis une base **MongoDB**.
* **Transformation** : Utilisation de **Polars** pour calculer le taux d'occupation mensuel et les statistiques de performance des hôtes.
* **Nettoyage** : Conversion automatique des objets complexes (JSON/Object) en types scalaires compatibles CSV.
* **Chargement** : Génération d'un fichier "Master" unique regroupant toutes les dimensions et métriques.

---

## Etapes pour lancer le projet

### Etape 1 : Télécharger le code

1. Cliquer sur le bouton vert `<> Code`.
2. Cliquer sur **Download ZIP**.
3. Extraire l'ensemble des fichiers dans le dossier où vous souhaitez stocker le projet et les données.

### Etape 2 : Installer Python et ouvrir le terminal

1. Télécharger [Python](https://www.python.org/downloads/) et [installez-le](https://fr.wikihow.com/installer-Python).
2. Ouvrir le terminal de commande :
   * **Pour les utilisateurs de Windows** : [démarche à suivre](https://support.kaspersky.com/fr/common/windows/14637#block0)  
   * **Pour les utilisateurs de Mac OS** : [démarche à suivre](https://support.apple.com/fr-fr/guide/terminal/apd5265185d-f365-44cb-8b09-71a064a42125/mac)  
   * **Pour les utilisateurs de Linux** : ouvrez directement votre terminal habituel.

### Etape 3 : Créer un environnement virtuel

#### Créer l’environnement :
```
python3 -m venv .venv
```
#### Activer l’environnement :

- Linux / Mac OS :
```
source ;venv/bin/activate
```  

- Windows :

```
.venv\Scripts\activate.bat
```

### Etape 4 : Installer les dépendances
```
pip install -r requirements.txt
```

## 📊 Utilisation et Visualisation  
  
- **Lancer l'analyse** : Exécutez le script avec la commande : python analyse.py.  
  
- **Récupérer les résultats** : Le script génère plusieurs fichiers, dont le fichier principal : donnees_combinees_master.csv.  
  
### Visualisation Tableau :

- Connectez-vous à Tableau Cloud.

- Créez une nouvelle source de données en important le fichier donnees_combinees_master.csv.

- Utilisez les colonnes calculées (taux_occupation_pct, mediane_globale_avis) pour vos tableaux de bord.

## 🛠️ Stack Technique
  
**Base de données** : MongoDB (NoSQL)

**Traitement de données** : Python 3.12 & Polars

**Versionning** : Git & GitHub

**BI** : Tableau Cloud
