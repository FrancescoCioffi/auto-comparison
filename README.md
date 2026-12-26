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

## Note legali
- Questo è un progetto didattico/portfolio.
- Non fare scraping massivo o sistematico dei siti target.
- Rispetta sempre i Terms of Service di Facebook Marketplace, Subito.it, AutoScout24.
- L'IA locale (Ollama) non invia dati a server esterni.
- Per uso pubblico, verifica le normative vigenti (GDPR, copyright, ToS).
