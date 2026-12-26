# ai_extractor.py - Estrae dati con IA locale (Ollama, gratis)
import requests
import json

def extract_with_ollama(text):
    """Invia testo a modello locale Ollama e restituisce JSON"""
    payload = {
        "model": "llama3.2",
        "prompt": f"""Estrai questi dati dall'annuncio auto sotto. Restituisci SOLO un oggetto JSON con questi campi esatti: marca, modello, anno, chilometri (numero solo), prezzo (numero solo, in euro), stato (una parola: "ottimo", "buono", "accettabile", "poor"). Se manca un campo, metti null.

        Testo annuncio:
        {text[:2000]}

        JSON richiesto:""",
        "stream": False
    }

    response = requests.post(
        "http://localhost:11434/api/generate",
        json=payload,
        timeout=60
    )

    if response.status_code == 200:
        result = response.json()
        text_response = result.get("response", "")
        start = text_response.find('{')
        end = text_response.rfind('}') + 1
        if start >= 0 and end > start:
            json_str = text_response[start:end]
            try:
                return json.loads(json_str)
            except:
                return {"raw": text_response}
    return {"errore": "Modello non disponibile o errore API"}

# Test rapido
if __name__ == "__main__":
    import json
    testo_exemplo = """
    Vendo Fiat Panda 4x4 anno 2010, 140.000 km, motore 1.2 benzina.
    Buon stato, gomme nuove, nessun incidente.
    Prezzo: 3500 euro.
    """
    risultato = extract_with_ollama(testo_exemplo)
    print("Risultato IA:", json.dumps(risultato, indent=2, ensure_ascii=False))
