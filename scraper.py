# scraper.py - Estrae testo da annunci auto/moto di vari marketplace
# NOTA: Progetto didattico/portfolio. Non fare scraping massivo.
import requests
from bs4 import BeautifulSoup

PLATFORMS = {
    "subito.it": "Subito.it",
    "facebook.com/marketplace": "Facebook Marketplace",
    "autoscout24": "AutoScout24",
    "ebay-kleinanzeigen": "eBay Kleinanzeigen",
    "ebay.it": "eBay Italy",
}

def detect_platform(url):
    """Rileva la piattaforma dal URL"""
    url_lower = url.lower()
    for key, name in PLATFORMS.items():
        if key in url_lower:
            return name
    return "Altro marketplace"

def get_page_text(url):
    """Scarica e pulisce il testo di una pagina annuncio"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
                      'AppleWebKit/537.36 (KHTML, like Gecko) '
                      'Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        r = requests.get(url, headers=headers, timeout=20)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        for s in soup(["script", "style", "nav", "footer", "header"]):
            s.decompose()
        return soup.get_text(separator=' ', strip=True)
    except Exception as e:
        return f"Errore: {e}"

if __name__ == "__main__":
    test_url = "https://www.subito.it/auto-annunci/"
    testo = get_page_text(test_url)
    print(f"Piattaforma: {detect_platform(test_url)}")
    print(f"Lunghezza testo estratto: {len(testo)} caratteri")
    print("Primi 300 caratteri:", testo[:300])
