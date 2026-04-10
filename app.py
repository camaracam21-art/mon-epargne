import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Configuration
st.set_page_config(page_title="Trésorerie Michou", page_icon="💰")

# Paramètres financiers
SALAIRE = 7000000
OBJECTIF_EPARGNE = 4000000
BUDGET_VIE = SALAIRE - OBJECTIF_EPARGNE

# Chargement/Initialisation des données
DB_FILE = "depenses.csv"
if not os.path.exists(DB_FILE):
    df = pd.DataFrame(columns=["Date", "Libellé", "Catégorie", "Montant"])
    df.to_csv(DB_FILE, index=False)

df = pd.read_csv(DB_FILE)

# Interface
st.title("🛡️ Le Gardien de l'Épargne")
st.subheader(f"Objectif mensuel : {OBJECTIF_EPARGNE:,} GNF")

# Sidebar pour saisie
with st.sidebar:
    st.header("Nouvelle Opération")
    date_op = st.date_input("Date", datetime.now())
    libelle = st.text_input("Désignation")
    cat = st.selectbox("Catégorie", ["Loyer", "Nourriture", "Transport", "Loisirs", "Divers"])
    montant = st.number_input("Montant (GNF)", min_value=0, step=1000)
    
    if st.button("Enregistrer"):
        new_row = pd.DataFrame([[date_op, libelle, cat, montant]], columns=df.columns)
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(DB_FILE, index=False)
        st.success("Enregistré !")

# Calculs
total_sorties = df["Montant"].sum()
solde_disponible = BUDGET_VIE - total_sorties

# Affichage des métriques
c1, c2 = st.columns(2)
with c1:
    st.metric("Total Dépensé", f"{total_sorties:,} GNF")
with c2:
    color = "normal" if solde_disponible > 0 else "inverse"
    st.metric("Seuil de Sécurité", f"{solde_disponible:,} GNF", delta=solde_disponible, delta_color=color)

# Alerte visuelle
if solde_disponible < 0:
    st.error(f"⚠️ ATTENTION : Ton épargne est entamée de {abs(solde_disponible):,} GNF !")
else:
    st.success(f"Bravo ! Tu respectes ton budget de vie de {BUDGET_VIE:,} GNF.")

# Historique
st.divider()
st.write("### Historique des sorties")
st.dataframe(df.sort_values(by="Date", ascending=False), use_container_width=True)

if st.button("Réinitialiser le mois"):
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        st.rerun()