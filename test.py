import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
import re
from datetime import datetime

# Configuration de la page
st.set_page_config(page_title="Data Client Cloud", page_icon="☁️")
st.title("📊 Formulaire Client vers Google Sheets")

# Connexion automatique via les secrets
conn = st.connection("gsheets", type=GSheetsConnection)

# Chargement des données existantes
try:
    # On lit la feuille "Feuille 1"
    existing_data = conn.read(worksheet="Feuille 1")
except Exception:
    existing_data = pd.DataFrame(columns=["Nom", "Prénom", "Email", "Date de Naissance"])

# Formulaire
with st.form("form_v2", clear_on_submit=True):
    nom = st.text_input("Nom :")
    prenom = st.text_input("Prénom :")
    email = st.text_input("Email :")
    dob = st.text_input("Date de naissance (JJ/MM/AAAA) :")
    
    submit = st.form_submit_button("SUBMIT")

# Fonction de validation
def valider_date(date_texte):
    if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", date_texte):
        return False, "Format requis : JJ/MM/AAAA"
    try:
        datetime.strptime(date_texte, "%d/%m/%Y")
        return True, ""
    except ValueError:
        return False, "Date invalide."

# Logique d'envoi
if submit:
    if nom and email and dob:
        valide, msg = valider_date(dob)
        if not valide:
            st.error(msg)
        else:
            # Création de la ligne
            nouvelle_ligne = pd.DataFrame([{
                "Nom": nom,
                "Prénom": prenom,
                "Email": email,
                "Date de Naissance": dob
            }])
            
            # Mise à jour
            updated_df = pd.concat([existing_data, nouvelle_ligne], ignore_index=True)
            conn.update(worksheet="Feuille 1", data=updated_df)
            
            st.success(f"Bravo {prenom} ! Les données sont sécurisées sur le Cloud.")
            st.balloons()
    else:
        st.error("Champs obligatoires manquants !")