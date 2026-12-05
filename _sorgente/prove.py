"""Rifà gpt/prove/prove.json dai file che trovi in gpt/prove/ (lo lancia anche build.py).
Convenzione dei nomi: tutto minuscolo, niente spazi, estensione jpg, jpeg, png o webp
  <comando>-dopo.jpg      il risultato di ChatGPT: senza questo file la prova non compare
  <comando>-prima.jpg     la foto di partenza di quella prova (facoltativa)
  partenza-tu.jpg         la tua foto di partenza: fa da «prima» in tutte le prove con la persona che non hanno un -prima loro
  partenza-prodotto.jpg   lo stesso per le prove della pagina Prodotto
<comando> è il comando senza la barra e senza segni: /headshot -> headshot · /35mm -> 35mm · «low angle» -> lowangle
  ricetta<nome>-dopo.jpg  il risultato di una ricetta: ricettafeed, ricettareel, ricettacarosello, ricettaprodotto, ricettatrend
Poi si pubblica come sempre: la prova compare accanto al suo comando, nella sezione giusta, da sola.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dati import SEZIONI, RICETTE  # noqa: E402

from percorsi import SITO  # noqa: E402
CART = os.path.join(SITO, "prove")
EXT = r"(?:jpg|jpeg|png|webp)"


def main(cart=None):
    cart = cart or CART
    noti = {re.sub(r"[^a-z0-9]", "", c.lower()) for s in SEZIONI.values() for c, _ in s["comandi"]}
    noti |= {"ricetta" + k for k in RICETTE}  # il risultato di una ricetta: ricettafeed-dopo.jpg, ricettareel-dopo.jpg, ...
    partenza, prove, avvisi = {}, {}, []
    for f in sorted(os.listdir(cart)):
        if f.startswith(".") or f == "prove.json":
            continue
        m = re.fullmatch(r"partenza-(tu|prodotto)\." + EXT, f)
        if m:
            partenza[m.group(1)] = f
            continue
        m = re.fullmatch(r"([a-z0-9]+)-(prima|dopo)\." + EXT, f)
        if not m:
            avvisi.append(f"nome non valido (vedi prove.py): {f}")
            continue
        cmd, tipo = m.groups()
        if cmd not in noti:
            avvisi.append(f"comando sconosciuto «{cmd}»: {f}")
        prove.setdefault(cmd, {})[tipo] = f
    for cmd, v in list(prove.items()):
        if "dopo" not in v:
            avvisi.append(f"manca {cmd}-dopo: la prova di {cmd} non compare")
            del prove[cmd]
    with open(os.path.join(cart, "prove.json"), "w", encoding="utf-8") as fh:
        json.dump({"partenza": partenza, "prove": prove}, fh, ensure_ascii=False, indent=1)
    print(f"prove: {len(prove)} comandi con la prova, partenze: {sorted(partenza) or '-'}")
    for a in avvisi:
        print("   attenzione:", a)


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None)  # con un percorso rifà il manifesto di un'altra cartella (prove di anteprima)
