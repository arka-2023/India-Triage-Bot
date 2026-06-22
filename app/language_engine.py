SYMPTOM_MAP = {

    # English
    "chest pain": "chest pain",
    "cough": "cough",
    "headache": "headache",

    # Bengali
    "বুকে ব্যথা": "chest pain",
    "কাশি": "cough",
    "মাথা ব্যথা": "headache",

    # Hindi
    "सीने में दर्द": "chest pain",
    "खांसी": "cough",
    "सिर दर्द": "headache",

    # Tamil
    "மார்பு வலி": "chest pain",
    "இருமல்": "cough",
    "தலைவலி": "headache",

    # Telugu
    "ఛాతి నొప్పి": "chest pain",
    "దగ్గు": "cough",
    "తలనొప్పి": "headache",

    # Kannada
    "ಎದೆ ನೋವು": "chest pain",
    "ಕೆಮ್ಮು": "cough",
    "ತಲೆನೋವು": "headache",

    # Malayalam
    "നെഞ്ചുവേദന": "chest pain",
    "ചുമ": "cough",
    "തലവേദന": "headache",

    # Marathi
    "छातीत दुखणे": "chest pain",
    "खोकला": "cough",
    "डोकेदुखी": "headache",

    # Gujarati
    "છાતીમાં દુખાવો": "chest pain",
    "ઉધરસ": "cough",
    "માથાનો દુખાવો": "headache",

    # Punjabi
    "ਛਾਤੀ ਦਰਦ": "chest pain",
    "ਖੰਘ": "cough",
    "ਸਿਰ ਦਰਦ": "headache",

    # Odia
    "ଛାତି ବେଦନା": "chest pain",
    "କାଶ": "cough",
    "ମୁଣ୍ଡ ବେଦନା": "headache",

    # Urdu
    "سینے میں درد": "chest pain",
    "کھانسی": "cough",
    "سر درد": "headache"
}


def normalize_symptom(text):

    text = (
        text.strip()
        .lower()
        .replace("  ", " ")
    )

    print("INPUT =", text)

    result = SYMPTOM_MAP.get(
        text,
        text
    )

    print("NORMALIZED =", result)

    return result
