from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Braille Converter API", version="1.0")

# Mapeo base: letras y dígitos (sin prefijo numérico). Prefijo se añade en runtime.
A2B = {
    "a":"⠁","b":"⠃","c":"⠉","d":"⠙","e":"⠑","f":"⠋","g":"⠛","h":"⠓","i":"⠊","j":"⠚",
    "k":"⠅","l":"⠇","m":"⠍","n":"⠝","o":"⠕","p":"⠏","q":"⠟","r":"⠗","s":"⠎","t":"⠞",
    "u":"⠥","v":"⠧","w":"⠺","x":"⠭","y":"⠽","z":"⠵",
    "0":"⠚","1":"⠁","2":"⠃","3":"⠉","4":"⠙","5":"⠑","6":"⠋","7":"⠛","8":"⠓","9":"⠊",
    " ":" ",".":"⠲", ",":"⠂"
}

CAPITAL_PREFIX = "⠠"
NUMBER_PREFIX  = "⠼"

def to_braille_unicode(text: str) -> str:
    out = []
    digit_mode = False
    for ch in text:
        if ch.isalpha():
            # Mayúscula: prefijo de mayúscula + letra minúscula en braille
            if ch.isupper():
                out.append(CAPITAL_PREFIX + A2B.get(ch.lower(), ch))
            else:
                out.append(A2B.get(ch, ch))
            digit_mode = False
        elif ch.isdigit():
            if not digit_mode:
                out.append(NUMBER_PREFIX)
                digit_mode = True
            out.append(A2B.get(ch, ch))
        else:
            digit_mode = False
            out.append(A2B.get(ch.lower(), ch))
    return "".join(out)

class Payload(BaseModel):
    texto: str
    grado: int = 0
    puntos: int = 6

class Result(BaseModel):
    braille: str

@app.post("/transcribir", response_model=Result)
def transcribir(p: Payload):
    braille = to_braille_unicode(p.texto)
    return {"braille": braille}