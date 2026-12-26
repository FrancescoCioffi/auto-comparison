# app.py - Comparatore Auto/Moto con IA locale (Paste & Compare)
import streamlit as st
import json
from ai_extractor import extract_with_ia, confronta_annunci

st.set_page_config(page_title="Comparatore Auto/Moto Gratuito", page_icon="🚗", layout="wide")

st.title("🚗 Comparatore Auto/Moto con IA")
st.caption("Incolla il testo di annunci da qualsiasi marketplace e l'IA li confronta")

# Sidebar per info
with st.sidebar:
    st.header("ℹ️ Come funziona")
    st.markdown("""
    1. Vai su Subito.it, Facebook Marketplace, AutoScout24, eBay...
    2. Copia il testo dell'annuncio
    3. Incollalo qui sotto
    4. L'IA estrae i dati
    5. Confronta gli annunci
    """)
    st.divider()
    st.caption("⚠️ 100% locale - nessun dato inviato a server esterni")

# Input per più annunci
st.subheader("📋 Inserisci annunci da confrontare")

num_annunci = st.slider("Quanti annunci vuoi confrontare?", 1, 5, 2)

# Usa session_state per mantenere il testo
if "testi" not in st.session_state:
    st.session_state.testi = [""] * 5

annunci = []
for i in range(num_annunci):
    st.session_state.testi[i] = st.text_area(
        f"Annuncio {i+1}:",
        value=st.session_state.testi[i],
        height=150,
        placeholder="es. Fiat Panda 4x4 anno 2010, 140.000 km, motore 1.2 benzina. Buon stato, gomme nuove. Prezzo: 3500 euro."
    )
    if st.session_state.testi[i].strip():
        annunci.append(st.session_state.testi[i].strip())

if st.button("🔍 Analizza e Confronta", type="primary"):
    if not annunci:
        st.error("⚠️ Incolla almeno un annuncio nel campo di testo qui sopra")
    else:
        with st.spinner("🤖 IA analizza gli annunci..."):
            risultati = []
            for i, testo in enumerate(annunci):
                dati = extract_with_ollama(testo, "Paste & Compare")
                risultati.append(dati)

        st.success("✅ Analisi completata!")

        # Confronto
        confronto = confronta_annunci(risultati)

        # Mostra risultati in tabella
        st.subheader("📊 Risultati Confronto")

        cols = st.columns(len(risultati))
        for i, dati in enumerate(risultati):
            with cols[i]:
                st.markdown(f"### Annuncio {i+1}")
                st.metric("Marca", dati.get("marca", "N/A"))
                st.metric("Modello", dati.get("modello", "N/A"))
                st.metric("Anno", dati.get("anno", "N/A"))
                st.metric("Km", f"{dati.get('chilometri', 'N/A')} km")
                st.metric("Prezzo", f"{dati.get('prezzo', 'N/A')} €")
                stato = dati.get("stato", "N/A")
                if stato:
                    if "ottimo" in str(stato).lower():
                        st.success(f"Stato: {stato}")
                    elif "poor" in str(stato).lower() or "accettabile" in str(stato).lower():
                        st.error(f"Stato: {stato}")
                    else:
                        st.warning(f"Stato: {stato}")

                # Dettagli aggiuntivi
                if dati.get("tipo_carburante"):
                    st.caption(f"⛽ {dati['tipo_carburante']}")
                if dati.get("cambio"):
                    st.caption(f"⚙️ {dati['cambio']}")
                if dati.get("problemi_potenziali"):
                    with st.expander("⚠️ Problemi potenziali"):
                        for p in dati["problemi_potenziali"]:
                            st.write(f"- {p}")
                if dati.get("costo_riparazioni_stimato"):
                    st.metric("Costo riparazioni stimato", f"{dati['costo_riparazioni_stimato']} €")
                if dati.get("consiglio_acquisto"):
                    consiglio = str(dati["consiglio_acquisto"]).lower()
                    if "consigliato" in consiglio:
                        st.success(f"✅ {dati['consiglio_acquisto']}")
                    elif "sconsigliato" in consiglio:
                        st.error(f"❌ {dati['consiglio_acquisto']}")
                    else:
                        st.warning(f"⚠️ {dati['consiglio_acquisto']}")
                if dati.get("motivazione"):
                    st.caption(dati["motivazione"])

        # Confronto prezzi
        st.subheader("💰 Confronto Prezzi")
        prezzi = [d.get("prezzo") for d in risultati if d.get("prezzo")]
        if prezzi:
            st.bar_chart(prezzi)

        # Miglior affare
        if confronto:
            st.subheader("🏆 Miglior Affare")
            st.success(f"**Annuncio {confronto['miglior_annuncio']}** è il miglior affare (score: {confronto['miglior_score']}/230)")
            st.caption(f"Differenza di prezzo tra gli annunci: {confronto['differenza_prezzo']} €")

        with st.expander("🔧 Vedi JSON estratto grezzo"):
            st.code(json.dumps(risultati, indent=2, ensure_ascii=False), language="json")

st.divider()
st.caption("⚠️ Progetto didattico/portfolio. Rispetta i ToS dei siti. IA locale (Ollama) - zero costi.")
