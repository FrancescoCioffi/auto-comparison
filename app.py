# app.py - Interfaccia web Streamlit (gratis)
import streamlit as st
import json
from scraper import get_page_text
from ai_extractor import extract_with_ollama

st.set_page_config(page_title="Comparatore Auto Gratuito", page_icon="🚗")

st.title("🚗 Comparatore Automatico Annunci Auto/Moto")
st.caption("Inserisci un URL e l'IA estrae i dati per confrontarli")

url_input = st.text_input("🔗 Incolla l'URL dell'annuncio:",
                           placeholder="es. https://www.subito.it/auto/...")

if st.button("🔍 Analizza annuncio", type="primary"):
    if not url_input:
        st.error("Per favore incolla un URL")
    elif not url_input.startswith("http"):
        st.error("URL non valido")
    else:
        with st.spinner("📡 Scarico pagina..."):
            testo = get_page_text(url_input)
            st.info(f"Testo estratto ({len(testo)} caratteri)")

        with st.spinner("🤖 IA analizza descrizione..."):
            dati = extract_with_ollama(testo)

        st.success("✅ Analisi completata!")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Marca", dati.get("marca", "N/A"))
            st.metric("Modello", dati.get("modello", "N/A"))
        with col2:
            st.metric("Anno", dati.get("anno", "N/A"))
            st.metric("Km", f"{dati.get('chilometri', 'N/A')} km")
        with col3:
            st.metric("Prezzo", f"{dati.get('prezzo', 'N/A')} €")
            stato = dati.get("stato", "N/A")
            if stato:
                if "ottimo" in str(stato).lower():
                    st.success(f"Stato: {stato}")
                elif "poor" in str(stato).lower() or "accettabile" in str(stato).lower():
                    st.error(f"Stato: {stato}")
                else:
                    st.warning(f"Stato: {stato}")

        with st.expander("🔧 Vedi JSON estratto grezzo"):
            st.code(json.dumps(dati, indent=2, ensure_ascii=False), language="json")

st.divider()
st.caption("⚠️ Rispetta i Terms of Service dei siti. Usa con rate limiting (attendi 2-3 secondi tra una ricerca e l'altra).")
