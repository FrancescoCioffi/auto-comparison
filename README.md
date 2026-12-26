# Comparatore Auto/Moto - Portfolio Project (18enne)

Progetto dimostrativo: estrae dati da annunci auto/moto usando IA locale (Ollama) e li confronta.

## Stack
- Python 3.9+
- Ollama (IA locale, gratis)
- Streamlit (UI web, gratis)
- BeautifulSoup4 + Requests (scraping dimostrativo)

## Come avviare

1. Installa Ollama: https://ollama.com/download
2. Avvia Ollama: `ollama serve`
3. Scarica modello: `ollama pull llama3.2`
4. Installa dipendenze: `pip3 install -r requirements.txt`
5. Avvia app: `streamlit run app.py`

## Come si usa (Paste & Compare)

1. Vai su Subito.it, Facebook Marketplace, AutoScout24, eBay...
2. Copia il testo dell'annuncio
3. Incollalo nell'app
4. L'IA estrae i dati automaticamente
5. Confronta gli annunci affiancati

## Piattaforme supportate
- Subito.it
- Facebook Marketplace
- AutoScout24
- eBay Italy / Kleinanzeigen
- Qualsiasi altro marketplace (basta incollare il testo)

## Note legali
- **Progetto didattico/portfolio**, non commerciale.
- **Nessuno scraping automatico**: l'utente copia manualmente il testo.
- **Nessun dato inviato a server esterni**: IA locale (Ollama).
- **Rispetta i ToS dei siti**: non fare scraping massivo.
- **GDPR**: nessun dato personale raccolto o conservato.
- **Copyright**: i testi degli annunci appartengono ai loro autori; questo strumento li analizza solo localmente.

## Disclaimer
Questo strumento è fornito "as-is" per scopi educativi. L'utente è responsabile del rispetto dei Terms of Service delle piattaforme utilizzate.
