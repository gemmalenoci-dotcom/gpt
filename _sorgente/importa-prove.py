"""Porta nel sito le foto di prova che ha fatto Gemma in ChatGPT: converte in jpg (max 720 px di larghezza, leggeri per il web)
e le salva in gpt/prove/ con i nomi della convenzione (vedi prove.py). Poi rifà prove/prove.json.
Uso: python3 importa-prove.py "<cartella con le foto>" [mappa.json]
I file che hanno già il nome giusto (es. headshot-dopo.png, partenza-tu.jpg, ricettafeed-dopo.png) si copiano così.
Quelli con nome casuale (UUID di ChatGPT o IMG_xxxx) si riconoscono con la mappa: {"411F59B2": "personalbrand-dopo", ...} (basta l'inizio del nome),
oppure {"8C525F8A": {"nome": "x-dopo", "ritaglia": [sinistra, alto, destra, basso]}} per togliere i bordi degli screenshot.
Con le prove della prossima volta conviene dare ai file direttamente il nome giusto: niente mappa da fare.
"""
import json
import os
import re
import sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from percorsi import SITO  # noqa: E402
DEST = os.path.join(SITO, "prove")
MAX_W = 720
OK = re.compile(r"^(partenza-(tu|prodotto)|[a-z0-9]+-(prima|dopo))$")


def main():
    src = os.path.abspath(sys.argv[1])
    mappa = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else {}
    fatti, saltati = [], []
    for f in sorted(os.listdir(src)):
        base, ext = os.path.splitext(f)
        if ext.lower() not in (".png", ".jpg", ".jpeg", ".webp", ".heic") or f.startswith("."):
            continue
        nome, rit = None, None
        if OK.match(base.lower()):
            nome = base.lower()
        else:
            for k, v in mappa.items():
                if base.upper().startswith(k.upper()):
                    nome, rit = (v, None) if isinstance(v, str) else (v["nome"], v.get("ritaglia"))
                    break
        if not nome:
            saltati.append(f)
            continue
        im = Image.open(os.path.join(src, f)).convert("RGB")
        if rit:
            l, t, r, b = rit
            im = im.crop((l, t, im.size[0] - r, im.size[1] - b))
        if im.size[0] > MAX_W:
            im = im.resize((MAX_W, round(im.size[1] * MAX_W / im.size[0])), Image.LANCZOS)
        im.save(os.path.join(DEST, nome + ".jpg"), quality=82, optimize=True)
        fatti.append(nome)
    print(f"importate {len(fatti)} immagini in {DEST}")
    if saltati:
        print("senza nome né mappa, saltate:", ", ".join(saltati))
    sys.path.insert(0, HERE)
    import prove
    prove.main(DEST)


if __name__ == "__main__":
    main()
