# ai_extractor.py - Estrae dati da annunci auto/moto con IA
# Prova prima Ollama (locale), poi Hugging Face (cloud, gratis)
import requests
import json
import os

def extract_with_ollama(text, piattaforma=""):
    """Invia testo a modello locale Ollama e restituisce JSON"""
    payload = {
        "model": "llama3.2",
        "prompt": f"""Sei un esperto di auto e moto. Analizza questo annuncio e restituisci SOLO un oggetto JSON con questi campi esatti:

- marca: marca del veicolo
- modello: modello
- anno: anno di immatricolazione (numero)
- chilometri: chilometri percorsi (numero)
- prezzo: prezzo richiesto in euro (numero)
- stato: una parola tra "ottimo", "buono", "accettabile", "poor"
- tipo_carburante: benzina/diesel/gpl/metano/elettrico/ibrido
- cambio: manuale/automatico
- cilindrata: cilindrata in cc (numero o null)
- problemi_potenziali: lista di problemi potenziali basati su anno/km/stato (array di stringhe)
- costo_riparazioni_stimato: stima costo riparazioni in euro (numero)
- consiglio_acquisto: "consigliato", "da valutare", "sconsigliato"
- motivazione: spiegazione breve del consiglio

Piattaforma: {piattaforma}
Testo annuncio:
{text[:2500]}

JSON richiesto:""",
        "stream": False
    }

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json=payload,
            timeout=90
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
                    return {"raw": text_response, "errore": "JSON non valido"}
    except:
        pass
    return None

def extract_with_huggingface(text, piattaforma=""):
    """Fallback gratuito: usa Hugging Face Inference API"""
    # Token dalla variabile d'ambiente (configurato su Streamlit Cloud)
    hf_token = os.environ.get("HF_TOKEN", "")
    if not hf_token:
        return {"errore": "Token Hugging Face non configurato. Imposta HF_TOKEN nelle variabili d'ambiente."}

    API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"
    headers = {"Authorization": f"Bearer {hf_token}"}

    prompt = f"""Sei un esperto di auto e moto. Analizza questo annuncio e restituisci SOLO un oggetto JSON con questi campi esatti:

- marca: marca del veicolo
- modello: modello
- anno: anno di immatricolazione (numero)
- chilometri: chilometri percorsi (numero)
- prezzo: prezzo richiesto in euro (numero)
- stato: una parola tra "ottimo", "buono", "accettabile", "poor"
- tipo_carburante: benzina/diesel/gpl/metano/elettrico/ibrido
- cambio: manuale/automatico
- cilindrata: cilindrata in cc (numero o null)
- problemi_potenziali: lista di problemi potenziali basati su anno/km/stato (array di stringhe)
- costo_riparazioni_stimato: stima costo riparazioni in euro (numero)
- consiglio_acquisto: "consigliato", "da valutare", "sconsigliato"
- motivazione: spiegazione breve del consiglio

Piattaforma: {piattaforma}
Testo annuncio:
{text[:2000]}

JSON richiesto:"""

    try:
        response = requests.post(API_URL, headers=headers, json={"inputs": prompt}, timeout=60)
        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                text_response = result[0].get("generated_text", "")
                start = text_response.find('{')
                end = text_response.rfind('}') + 1
                if start >= 0 and end > start:
                    json_str = text_response[start:end]
                    try:
                        return json.loads(json_str)
                    except:
                        return {"raw": text_response, "errore": "JSON non valido"}
        elif response.status_code == 503:
            return {"errore": "Modello in caricamento, riprova tra 30 secondi"}
        else:
            return {"errore": f"Errore API Hugging Face: {response.status_code}"}
    except Exception as e:
        return {"errore": f"Errore connessione Hugging Face: {str(e)}"}

def extract_with_ia(text, piattaforma=""):
    """Prova prima Ollama (locale), poi Hugging Face (cloud)"""
    # 1. Prova Ollama locale
    result = extract_with_ollama(text, piattaforma)
    if result is not None and "errore" not in result:
        return result

    # 2. Fallback a Hugging Face
    result = extract_with_huggingface(text, piattaforma)
    if result is not None:
        return result

    return {"errore": "Nessun servizio IA disponibile. Installa Ollama localmente o configura HF_TOKEN."}

def confronta_annunci(risultati):
    """Genera un confronto tra annunci analizzati"""
    if len(risultati) < 2:
        return None

    scores = []
    for d in risultati:
        score = 0
        if d.get("prezzo"):
            score += max(0, (5000 - min(d["prezzo"], 5000)) / 50)
        if d.get("chilometri"):
            score += max(0, (200000 - min(d["chilometri"], 200000)) / 2000)
        if d.get("stato"):
            stato = str(d["stato"]).lower()
            if "ottimo" in stato:
                score += 50
            elif "buono" in stato:
                score += 30
            elif "accettabile" in stato:
                score += 10
        if d.get("consiglio_acquisto"):
            consiglio = str(d["consiglio_acquisto"]).lower()
            if "consigliato" in consiglio:
                score += 30
            elif "valutare" in consiglio:
                score += 10
        scores.append(round(score, 1))

    best_idx = scores.index(max(scores))

    return {
        "scores": scores,
        "miglior_annuncio": best_idx + 1,
        "miglior_score": scores[best_idx],
        "differenza_prezzo": max(d.get("prezzo", 0) for d in risultati) - min(d.get("prezzo", 0) for d in risultati) if risultati else 0,
    }

if __name__ == "__main__":
    import json
    testo_exemplo = """
    Vendo Fiat Panda 4x4 anno 2010, 140.000 km, motore 1.2 benzina.
    Buon stato, gomme nuove, nessun incidente.
    Prezzo: 3500 euro.
    """
    risultato = extract_with_ia(testo_exemplo, "Subito.it")
    print("Risultato IA:", json.dumps(risultato, indent=2, ensure_ascii=False))
    confronto = confronta_annunci([risultato])
    print("Confronto:", json.dumps(confronto, indent=2, ensure_ascii=False))
