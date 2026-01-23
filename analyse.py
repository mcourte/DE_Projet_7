import pymongo
import polars as pl

# 1. CONNEXION ET EXTRACTION
client = pymongo.MongoClient("mongodb://admin:Iloomph312@localhost:27017/")
db = client["booking_paris_lyon"]
collection = db["data"]

cursor = collection.find({}, {
    "neighbourhood_cleansed": 1,
    "room_type": 1,
    "number_of_reviews": 1,
    "availability_30": 1,
    "host_is_superhost": 1
})

# Conversion en DataFrame Polars 
df = pl.from_dicts(list(cursor))

print("----------------")
print("Taux moyen de réservation par type de logement")
# LOGIQUE : Si un logement est disponible 10 jours sur 30, il est réservé 20 jours.
# Formule : (30 - jours_disponibles) / 30
taux_logement = df.with_columns([
    ((30 - pl.col("availability_30")) / 30).alias("taux_reservation")
]).group_by("room_type").agg(
    pl.col("taux_reservation").mean().alias("taux_moyen")
)
print(taux_logement)

print("----------------")
print("Médiane des avis")
mediane_nombre_avis = df.select(
    pl.col("number_of_reviews").median().alias("mediane_globale_nb_avis")
)
print(mediane_nombre_avis)

print("----------------")
print("Performance Superhost")
mediane_hote = df.group_by("host_is_superhost").agg(
    pl.col("number_of_reviews").median().alias("mediane_avis")
)
print(mediane_hote)

print("----------------")
print("Densité par quartier")
densite_quartier = df.group_by("neighbourhood_cleansed").len().sort("len", descending=True)
print(densite_quartier)

print("----------------")
print("Top 10 des quartiers par occupation")
top_quartiers = df.with_columns([
    (((30 - pl.col("availability_30")) / 30) * 100).alias("taux_occupation_pourcentage")
]).group_by("neighbourhood_cleansed").agg(
    pl.col("taux_occupation_pourcentage").mean().round(2).alias("moyenne_occupation_mensuelle_%")
).sort("moyenne_occupation_mensuelle_%", descending=True)
print(top_quartiers.head(10))

# --- NETTOYAGE POUR LE FORMAT CSV ---
print("Nettoyage des colonnes complexes (Conversion Object -> String)...")
# Le format CSV ne supporte pas les objets complexes de MongoDB (comme l'ID).
for col_name in df.columns:
    dtype = str(df.schema[col_name])
    if "Object" in dtype or "List" in dtype or "Struct" in dtype:
        try:
            df = df.with_columns(pl.col(col_name).cast(pl.Utf8))
        except Exception:
            # Si vraiment impossible à convertir, on supprime pour ne pas bloquer l'export
            df = df.drop(col_name)

# --- CRÉATION DU FICHIER MASTER  ---
# On combine les données brutes et les calculs principaux dans un seul fichier.
df_final = df.with_columns([
    (((30 - pl.col("availability_30").cast(pl.Int64)) / 30) * 100).alias("taux_occupation_pct"),
    pl.col("number_of_reviews").median().alias("mediane_globale_avis")
])

# Suppression de l'ID technique avant l'écriture finale
if "_id" in df_final.columns:
    df_final = df_final.drop("_id")

df_final.write_csv("donnees_combinees_master.csv")

print("--------------------------------------------------")
print("Les données JSON de MongoDBCompass ont été transformées en CSV")