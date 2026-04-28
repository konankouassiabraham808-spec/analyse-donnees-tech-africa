# ============================================================
#  ANALYSE COMPLÈTE DE DONNÉES - ENTREPRISE TECH AFRICA
#  Copiez ce code dans votre logiciel Python et exécutez-le
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

# ── DONNÉES INTÉGRÉES (pas besoin de fichier CSV externe) ───
data = """ID_Transaction,Date,Nom_Client,Pays,Ville,Produit,Categorie,Quantite,Prix_Unitaire,Remise,Montant_Total,Vendeur,Mode_Paiement,Statut
1001,2024-01-05,Kouamé Brou,Côte d'Ivoire,Abidjan,Laptop Dell,Informatique,2,450000,0.05,855000,Aya Koné,Virement,Livré
1002,2024-01-08,Fatou Diallo,Sénégal,Dakar,Téléphone Samsung,Téléphonie,5,120000,0.10,540000,Moussa Traoré,Mobile Money,Livré
1003,2024-01-12,Jean Mensah,Ghana,Accra,Imprimante HP,Informatique,1,85000,0.00,85000,Aya Koné,Carte Bancaire,Livré
1004,2024-01-15,Amina Coulibaly,Mali,Bamako,Clavier USB,Accessoires,10,15000,0.00,150000,Salif Koné,Mobile Money,En cours
1005,2024-01-20,Pierre Gbagbo,Côte d'Ivoire,Bouaké,Écran 24 pouces,Informatique,3,95000,0.05,270750,Aya Koné,Espèces,Livré
1006,2024-01-22,Mariam Touré,Burkina Faso,Ouagadougou,Souris sans fil,Accessoires,8,12000,0.10,86400,Moussa Traoré,Mobile Money,Livré
1007,2024-01-28,Koffi Asante,Ghana,Kumasi,Laptop HP,Informatique,1,380000,0.00,380000,Salif Koné,Virement,Annulé
1008,2024-02-03,Seydou Bamba,Côte d'Ivoire,San Pedro,Tablette Samsung,Téléphonie,2,180000,0.05,342000,Aya Koné,Carte Bancaire,Livré
1009,2024-02-07,Adjoa Mensah,Ghana,Accra,Casque Audio,Accessoires,4,25000,0.00,100000,Moussa Traoré,Espèces,Livré
1010,2024-02-10,Ibrahima Sow,Sénégal,Dakar,Laptop Lenovo,Informatique,2,420000,0.10,756000,Salif Koné,Virement,Livré
1011,2024-02-14,Nadia Koné,Côte d'Ivoire,Abidjan,iPhone 14,Téléphonie,3,350000,0.05,997500,Aya Koné,Carte Bancaire,Livré
1012,2024-02-18,Omar Diarra,Mali,Bamako,Disque Dur 1To,Stockage,5,45000,0.00,225000,Moussa Traoré,Mobile Money,En cours
1013,2024-02-22,Christelle Ahou,Côte d'Ivoire,Yamoussoukro,Webcam HD,Accessoires,6,30000,0.05,171000,Salif Koné,Espèces,Livré
1014,2024-02-25,Mamadou Diop,Sénégal,Saint-Louis,Clé USB 64Go,Stockage,20,5000,0.00,100000,Aya Koné,Mobile Money,Livré
1015,2024-03-01,Kofi Boateng,Ghana,Accra,Laptop Asus,Informatique,1,390000,0.00,390000,Moussa Traoré,Virement,Livré
1016,2024-03-05,Aminata Bah,Guinée,Conakry,Téléphone Xiaomi,Téléphonie,4,95000,0.10,342000,Salif Koné,Mobile Money,Livré
1017,2024-03-10,Yves Ettien,Côte d'Ivoire,Abidjan,Routeur WiFi,Réseau,2,55000,0.00,110000,Aya Koné,Carte Bancaire,Livré
1018,2024-03-15,Fatoumata Camara,Guinée,Conakry,Imprimante Canon,Informatique,1,75000,0.05,71250,Moussa Traoré,Espèces,Annulé
1019,2024-03-18,Lamine Ndiaye,Sénégal,Dakar,Écran 27 pouces,Informatique,2,120000,0.05,228000,Salif Koné,Virement,Livré
1020,2024-03-22,Bintou Traoré,Burkina Faso,Ouagadougou,Chargeur USB-C,Accessoires,15,8000,0.00,120000,Aya Koné,Mobile Money,Livré
1021,2024-03-28,Sylvain Daho,Côte d'Ivoire,Abidjan,Laptop Dell,Informatique,3,450000,0.10,1215000,Moussa Traoré,Virement,Livré
1022,2024-04-02,Adama Kouyaté,Mali,Bamako,Téléphone Tecno,Téléphonie,6,80000,0.00,480000,Salif Koné,Mobile Money,En cours
1023,2024-04-08,Akosua Asante,Ghana,Accra,Clavier+Souris,Accessoires,5,22000,0.05,104500,Aya Koné,Espèces,Livré
1024,2024-04-12,Rokia Sanogo,Mali,Ségou,Disque SSD 500Go,Stockage,3,70000,0.00,210000,Moussa Traoré,Mobile Money,Livré
1025,2024-04-18,Théodore Kra,Côte d'Ivoire,Bouaké,Laptop HP,Informatique,1,380000,0.05,361000,Salif Koné,Carte Bancaire,Livré
1026,2024-04-22,Kadiatou Barry,Guinée,Kindia,Tablette Huawei,Téléphonie,2,160000,0.10,288000,Aya Koné,Mobile Money,Livré
1027,2024-04-28,Moustapha Fall,Sénégal,Thiès,Switch Réseau,Réseau,1,95000,0.00,95000,Moussa Traoré,Virement,En cours
1028,2024-05-03,Adjoua Yao,Côte d'Ivoire,Abidjan,iPhone 15,Téléphonie,2,480000,0.00,960000,Salif Koné,Carte Bancaire,Livré
1029,2024-05-08,Ismaël Ouédraogo,Burkina Faso,Bobo-Dioulasso,Laptop Lenovo,Informatique,2,420000,0.05,798000,Aya Koné,Virement,Livré
1030,2024-05-15,Grace Mensah,Ghana,Takoradi,Casque Bluetooth,Accessoires,3,35000,0.00,105000,Moussa Traoré,Espèces,Livré"""

# Chargement des données depuis la variable
df = pd.read_csv(StringIO(data))
df["Date"] = pd.to_datetime(df["Date"])
df["Mois"] = df["Date"].dt.month


# ════════════════════════════════════════════════════════════
# NIVEAU 1 — EXPLORATION DE BASE
# ════════════════════════════════════════════════════════════

print("=" * 60)
print("NIVEAU 1 — EXPLORATION DE BASE")
print("=" * 60)

print("\n--- Ex1 : 5 premières lignes ---")
print(df.head())

print("\n--- Ex2 : Infos générales ---")
print(df.info())

print("\n--- Ex3 : Statistiques descriptives ---")
print(df.describe())

print("\n--- Ex4 : Nombre de lignes et colonnes ---")
print(df.shape)

print("\n--- Ex5 : Noms des colonnes ---")
print(df.columns.tolist())


# ════════════════════════════════════════════════════════════
# NIVEAU 2 — FILTRAGE ET SÉLECTION
# ════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("NIVEAU 2 — FILTRAGE ET SÉLECTION")
print("=" * 60)

print("\n--- Ex6 : Commandes livrées ---")
livrees = df[df["Statut"] == "Livré"]
print(livrees[["Nom_Client", "Produit", "Montant_Total", "Statut"]])

print("\n--- Ex7 : Ventes de Côte d'Ivoire ---")
civ = df[df["Pays"] == "Côte d'Ivoire"]
print(civ[["Nom_Client", "Ville", "Produit", "Montant_Total"]])

print("\n--- Ex8 : Transactions > 500 000 FCFA ---")
grosses = df[df["Montant_Total"] > 500000]
print(grosses[["Nom_Client", "Produit", "Montant_Total"]])

print("\n--- Ex9 : Informatique livrée ---")
info_livree = df[(df["Categorie"] == "Informatique") & (df["Statut"] == "Livré")]
print(info_livree[["Nom_Client", "Produit", "Montant_Total"]])

print("\n--- Ex10 : Top 5 ventes (montant décroissant) ---")
top5 = df.sort_values("Montant_Total", ascending=False).head(5)
print(top5[["Nom_Client", "Produit", "Montant_Total"]])


# ════════════════════════════════════════════════════════════
# NIVEAU 3 — AGRÉGATION ET GROUPBY
# ════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("NIVEAU 3 — AGRÉGATION ET GROUPBY")
print("=" * 60)

print("\n--- Ex11 : Chiffre d'affaires total ---")
ca_total = df["Montant_Total"].sum()
print(f"CA Total : {ca_total:,.0f} FCFA")

print("\n--- Ex12 : CA par Catégorie ---")
ca_categorie = df.groupby("Categorie")["Montant_Total"].sum().sort_values(ascending=False)
print(ca_categorie.apply(lambda x: f"{x:,.0f} FCFA"))

print("\n--- Ex13 : Nombre de ventes par Pays ---")
ventes_pays = df.groupby("Pays")["ID_Transaction"].count().sort_values(ascending=False)
print(ventes_pays)

print("\n--- Ex14 : CA moyen par Vendeur ---")
ca_vendeur = df.groupby("Vendeur")["Montant_Total"].mean().sort_values(ascending=False)
print(ca_vendeur.apply(lambda x: f"{x:,.0f} FCFA"))

print("\n--- Ex15 : Montant total par Statut ---")
par_statut = df.groupby("Statut")["Montant_Total"].sum()
print(par_statut.apply(lambda x: f"{x:,.0f} FCFA"))


# ════════════════════════════════════════════════════════════
# NIVEAU 4 — MANIPULATION DE DATES
# ════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("NIVEAU 4 — MANIPULATION DE DATES")
print("=" * 60)

print("\n--- Ex16 : Mois de chaque transaction ---")
print(df[["Date", "Mois", "Produit"]].head(10))

print("\n--- Ex17 : CA par Mois ---")
ca_mois = df.groupby("Mois")["Montant_Total"].sum()
noms_mois = {1: "Janvier", 2: "Février", 3: "Mars", 4: "Avril", 5: "Mai"}
for mois, montant in ca_mois.items():
    print(f"  {noms_mois[mois]} : {montant:,.0f} FCFA")

print("\n--- Ex18 : Journée avec le plus de ventes ---")
best_day = df.groupby("Date")["Montant_Total"].sum().idxmax()
best_amount = df.groupby("Date")["Montant_Total"].sum().max()
print(f"  Meilleure journée : {best_day.strftime('%d/%m/%Y')} → {best_amount:,.0f} FCFA")


# ════════════════════════════════════════════════════════════
# NIVEAU 5 — VISUALISATIONS (5 graphiques)
# ════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("NIVEAU 5 — VISUALISATIONS")
print("=" * 60)
print("Génération des graphiques en cours...")

fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("Tableau de bord — Entreprise Tech Africa 2024", fontsize=16, fontweight="bold")

# ── Graphique 1 : CA par Catégorie (barres) ─────────────────
ca_cat = df.groupby("Categorie")["Montant_Total"].sum().sort_values()
colors = ["#2196F3", "#4CAF50", "#FF9800", "#E91E63", "#9C27B0", "#00BCD4"]
ca_cat.plot(kind="barh", ax=axes[0, 0], color=colors)
axes[0, 0].set_title("CA par Catégorie")
axes[0, 0].set_xlabel("Montant (FCFA)")
axes[0, 0].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M"))

# ── Graphique 2 : Répartition modes de paiement (camembert) ─
paiement = df["Mode_Paiement"].value_counts()
axes[0, 1].pie(paiement, labels=paiement.index, autopct="%1.1f%%",
               colors=["#FF6384", "#36A2EB", "#FFCE56", "#4CAF50"])
axes[0, 1].set_title("Modes de Paiement")

# ── Graphique 3 : CA par Mois (courbe) ──────────────────────
ca_m = df.groupby("Mois")["Montant_Total"].sum()
axes[0, 2].plot(ca_m.index, ca_m.values, marker="o", color="#2196F3",
                linewidth=2.5, markersize=8)
axes[0, 2].set_title("Évolution CA par Mois")
axes[0, 2].set_xlabel("Mois")
axes[0, 2].set_ylabel("Montant (FCFA)")
axes[0, 2].set_xticks([1, 2, 3, 4, 5])
axes[0, 2].set_xticklabels(["Jan", "Fév", "Mar", "Avr", "Mai"])
axes[0, 2].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M"))
axes[0, 2].grid(True, linestyle="--", alpha=0.5)

# ── Graphique 4 : CA par Vendeur (barres) ───────────────────
ca_v = df.groupby("Vendeur")["Montant_Total"].sum().sort_values(ascending=False)
ca_v.plot(kind="bar", ax=axes[1, 0], color=["#FF6384", "#36A2EB", "#FFCE56"])
axes[1, 0].set_title("CA par Vendeur")
axes[1, 0].set_ylabel("Montant (FCFA)")
axes[1, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M"))
axes[1, 0].tick_params(axis="x", rotation=15)

# ── Graphique 5 : Statut des commandes (barres) ─────────────
statut = df["Statut"].value_counts()
statut.plot(kind="bar", ax=axes[1, 1], color=["#4CAF50", "#FF9800", "#F44336"])
axes[1, 1].set_title("Statut des Commandes")
axes[1, 1].set_ylabel("Nombre de commandes")
axes[1, 1].tick_params(axis="x", rotation=15)

# ── Graphique 6 : Ventes par Pays ───────────────────────────
ventes_p = df.groupby("Pays")["Montant_Total"].sum().sort_values()
ventes_p.plot(kind="barh", ax=axes[1, 2], color="#9C27B0")
axes[1, 2].set_title("CA par Pays")
axes[1, 2].set_xlabel("Montant (FCFA)")
axes[1, 2].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M"))

plt.tight_layout()
plt.show()

print("\n✅ Analyse terminée avec succès !")
print(f"   Transactions analysées : {len(df)}")
print(f"   CA Total               : {df['Montant_Total'].sum():,.0f} FCFA")
print(f"   Pays couverts          : {df['Pays'].nunique()}")
print(f"   Produits différents    : {df['Produit'].nunique()}")