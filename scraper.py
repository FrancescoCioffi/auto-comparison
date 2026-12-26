# scraper.py - Estrae testo dalle pagine web
# NOTA: Questo è solo per uso dimostrativo. Non fare scraping massivo.
import requests
from bs4 import BeautifulSoup

def get_page_text(url):
    """Scarica e pulisce il testo di una pagina annuncio (solo per test)"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
                      'AppleWebKit/537.36 (KHTML, like Gecko) '
                      'Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        r = requests.get(url, headers=headers, timeout=15)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        for s in soup(["script", "style", "nav", "footer"]):
            s.decompose()
        return soup.get_text(separator=' ', strip=True)
    except Exception as e:
        return f"Errore: {e}"

# Test rapido se esegui direttamente
if __name__ == "__main__":
    test_url = "https://www.subito.it/auto-annunci/"
    testo = get_page_text(test_url)
    print(f"Lunghezza testo estratto: {len(testo)} caratteri")
    print("Primi 500 caratteri:", testo[:500])
