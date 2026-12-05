"""Dove sta il sito che si costruisce (usato da build.py, prove.py, testi.py, importa-prove.py e tutto.py)

Il sorgente funziona in due disposizioni, con lo stesso codice:
- nel repo online:  <repo>/_sorgente/ (la cartella si chiama _sorgente)    ->  il sito è la cartella madre
- su Drive:         .../_sorgente-gpt/ (con accanto la cartella gpt/) ->  il sito è ../gpt
Per forzarlo: variabile SITO_GPT=<cartella>, oppure build.py --sito <cartella> (serve per le prove in cartelle temporanee)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def trova_sito():
    scelto = os.environ.get("SITO_GPT")
    if scelto:
        return os.path.abspath(scelto)
    madre = os.path.abspath(os.path.join(HERE, ".."))
    if os.path.basename(HERE) == "_sorgente-gpt":   # disposizione di Drive: il sito sta accanto, in gpt/
        return os.path.join(madre, "gpt")
    return madre                                    # disposizione del repo (cartella _sorgente): il sito è la cartella madre


SITO = trova_sito()
