ALIASES = {
    "usa": "united states",
    "us": "united states",
    "uk": "united kingdom",
    "uae": "united arab emirates",
    #...
}

def normalize(text: str) -> str:
    text = text.strip().lower()
    return ALIASES.get(text, text)