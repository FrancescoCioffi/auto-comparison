# app.py - Comparatore Auto/Moto con IA locale (Paste & Compare)
import streamlit as st
import json
from ai_extractor import extract_with_ollama

st.set_page_config(page_title="Comparatore Auto/Moto Gratuito", page_icon="🚗")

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

annunci = []
for i in range(num_annunci):
    with st.expander(f"Annuncio {i+1}", expanded=(i < 2)):
        testo = st.text_area(
            f"Incolla qui il testo dell'annuncio {i+1}:",
            height=150,
            placeholder="es. Fiat Panda 4x4 anno 2010, 140.000 km, motore 1.2 benzina. Buon stato, gomme nuove. Prezzo: 3500 euro."
        )
        if testo:
            annunci.append(testo)

if st.button("🔍 Analizza e Confronta", type="primary"):
    if not annunci:
        st.error("Incolla almeno un annuncio")
    else:
        with st.spinner("🤖 IA analizza gli annunci..."):
            risultati = []
            for i, testo in enumerate(annunci):
                dati = extract_with_ollama(testo)
                risultati.append(dati)

        st.success("✅ Analisi completata!")

        # Mostra risultati in tabella
        st.subheader("📊 Risultati Confronto")

        # Crea colonna per ogni annuncio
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

        # Confronto prezzi
        st.subheader("💰 Confronto Prezzi")
        prezzi = [d.get("prezzo") for d in risultati if d.get("prezzo")]
        if prezzi:
            st.bar_chart(prezzi)

        # Miglior affare (logica semplice)
        st.subheader("🏆 Miglior Affare")
        if len(risultati) > 1 and all(d.get("prezzo") for d in risultati):
            # Calcola score: prezzo basso + km bassi + stato buono
            scores = []
            for d in risultati:
                score = 0
                if d.get("prezzo"):
                    score += (5000 - min(d["prezzo"], 5000)) / 50  # Max 100 punti
                if d.get("chilometri"):
                    score += (200000 - min(d["chilometri"], 200000)) / 2000  # Max 100 punti
                if d.get("stato"):
                    if "ottimo" in str(d["stato"]).lower():
                        score += 50
                    elif "buono" in str(d["stato"]).lower():
                        score += 30
                scores.append(score)
            best_idx = scores.index(max(scores))
            st.success(f"**Annuncio {best_idx+1}** sembra il miglior affare (score: {scores[best_idx]:.0f}/250)")

        with st.expander("🔧 Vedi JSON estratto grezzo"):
            st.code(json.dumps(risultati, indent=2, ensure_ascii=False), language="json")

st.divider()
st.caption("⚠️ Progetto didattico/portfolio. Rispetta i ToS dei siti. IA locale (Ollama) - zero costi.")
