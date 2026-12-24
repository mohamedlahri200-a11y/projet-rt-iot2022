from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

ICI = Path(__file__).parent
CONSEILS = {
    "DOS_SYN_Hping": "Limiter le débit et filtrer les connexions SYN",
    "DDOS_Slowloris": "Limiter la durée et le nombre de connexions HTTP",
    "ARP_poisioning": "Isoler la machine et contrôler les tables ARP",
    "Metasploit_Brute_Force_SSH": "Bloquer l'adresse et imposer des clés SSH",
}
NORMAL = ["MQTT_Publish", "Thing_Speak", "Wipro_bulb"]


def conseil(classe):
    if classe in NORMAL:
        return "Aucune action"
    return CONSEILS.get(classe, "Bloquer la source et vérifier les ports ouverts")


@st.cache_resource
def charger_modele():
    return joblib.load(ICI / "modele.joblib")


st.set_page_config(page_title="Détection d'attaques IoT", layout="wide")
st.title("Détection d'attaques IoT")
analyser, performance, a_propos = st.tabs(["Analyser", "Performance du modèle", "À propos"])

with analyser:
    fichier = st.file_uploader("Déposer un fichier CSV de flux réseau", type="csv")
    if fichier is None:
        st.info("Aucun fichier : l'exemple fourni est utilisé.")
    donnees = pd.read_csv(fichier or ICI / "exemple.csv")

    modele = charger_modele()
    colonnes = list(modele.feature_names_in_)
    manquantes = [c for c in colonnes if c not in donnees.columns]
    if manquantes:
        st.error("Colonnes manquantes : " + ", ".join(manquantes))
    else:
        probas = modele.predict_proba(donnees[colonnes])
        resultat = pd.DataFrame({
            "Classe prédite": modele.classes_[probas.argmax(axis=1)],
            "Score": probas.max(axis=1).round(2),
        })
        resultat["Action conseillée"] = resultat["Classe prédite"].map(conseil)
        attaques = resultat[~resultat["Classe prédite"].isin(NORMAL)]

        c1, c2, c3 = st.columns(3)
        c1.metric("Flux analysés", len(resultat))
        c2.metric("Attaques détectées", len(attaques))
        c3.metric("Types d'attaque", attaques["Classe prédite"].nunique())

        st.subheader("Nombre de flux par classe prédite")
        st.bar_chart(resultat["Classe prédite"].value_counts(), horizontal=True)
        st.subheader("Détail par flux")
        st.dataframe(resultat)
        st.download_button("Télécharger les résultats",
                           resultat.to_csv(index=False).encode("utf-8-sig"), "resultats.csv")

with performance:
    st.write("Résultats sur le jeu de test, jamais vu pendant l'entraînement.")
    st.dataframe(pd.read_csv(ICI / "performance.csv", index_col=0).round(3))
    st.image(str(ICI / "confusion.png"))

with a_propos:
    st.markdown("""
**Problématique :** reconnaître le type d'attaque à partir des statistiques d'un flux réseau.

**Données :** RT-IoT2022, UCI Machine Learning Repository.

**Limites :** l'application analyse des flux déjà enregistrés. Elle ne surveille pas un réseau
en direct et ne reconnaît que les 11 classes apprises. Le score n'est pas une certitude. Le modèle
vient d'un seul réseau de laboratoire et peut se tromper sur un autre réseau.

**Binôme :** Mohamed et Rafik Hadef, ENSAO GI4, 2026/2027.
""")
