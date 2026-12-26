# scraper.py - Estrae testo e immagini da annunci auto/moto
# NOTA: Progetto didattico/portfolio. Non fare scraping massivo.
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

PLATFORMS = {
    "subito.it": "Subito.it",
    "facebook.com/marketplace": "Facebook Marketplace",
    "autoscout24": "AutoScout24",
    "ebay-kleinanzeigen": "eBay Kleinanzeigen",
    "ebay.it": "eBay Italy",
    "ebay.com": "eBay",
}

def detect_platform(url):
    """Rileva la piattaforma dal URL"""
    url_lower = url.lower()
    for key, name in PLATFORMS.items():
        if key in url_lower:
            return name
    return "Altro marketplace"

def get_page_data(url):
    """Scarica pagina e estrae testo + immagini"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
                      'AppleWebKit/537.36 (KHTML, like Gecko) '
                      'Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'it-IT,it;q=0.9,en;q=0.8',
    }
    result = {"testo": "", "immagini": [], "piattaforma": detect_platform(url), "errore": None}
    try:
        r = requests.get(url, headers=headers, timeout=20)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')

        # Rimuovi script, stile, nav, footer
        for s in soup(["script", "style", "nav", "footer", "header"]):
            s.decompose()

        result["testo"] = soup.get_text(separator=' ', strip=True)

        # Estrai immagini
        base_url = f"{urlparse(url).scheme}://{urlparse(url).netloc}"

        # 1. og:image (immagine principale)
        og_image = soup.find("meta", property="og:image")
        if og_image and og_image.get("content"):
            result["immagini"].append(og_image["content"])

        # 2. img tags
        for img in soup.find_all("img"):
            src = img.get("src") or img.get("data-src") or img.get("data-lazy-src")
            if src:
                full_url = urljoin(url, src)
                # Filtra immagini piccole (icone, loghi)
                if not any(x in full_url.lower() for x in ["logo", "icon", "avatar", "sprite", "placeholder"]):
                    if full_url not in result["immagini"]:
                        result["immagini"].append(full_url)

        # Limita a 5 immagini
        result["immagini"] = result["immagini"][:5]

    except Exception as e:
        result["errore"] = str(e)

    return result

if __name__ == "__main__":
    test_url = "https://www.subito.it/auto-annunci/"
    data = get_page_data(test_url)
    print(f"Piattaforma: {data['piattaforma']}")
    print(f"Testo: {len(data['testo'])} caratteri")
    print(f"Immagini: {len(data['immagini'])}")
    if data['errore']:
        print(f"Errore: {data['errore']}")
    print("Prime 3 immagini:", data['immagini'][:3])
