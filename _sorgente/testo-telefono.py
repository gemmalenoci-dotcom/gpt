# Scrive il testo con tutti i comandi, da mettere sul telefono: ../../../club-e-lanci/RISORSE-LIMITI-COMANDI-TEMPLATE/GPT-comandi-per-il-telefono.txt
# Si rifà dopo ogni modifica a dati.py: python3 testo-telefono.py
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dati import BASI, NON_SOMIGLIA, SEZIONI, RICETTE  # noqa: E402

TIT = {"profilo": "FOTO PROFILO E PERSONAL BRAND", "copertine": "COPERTINE E CONTENUTI", "prodotto": "PRODOTTO E OFFERTA", "trend": "TREND",
       "schemi": "SCHEMI E INFOGRAFICHE", "luce": "LUCE, CINEMA E INQUADRATURA", "parole": "PAROLE SENZA LA BARRA (in inglese, funzionano da sole)"}
r = ["GPT · COMANDI PER LE FOTO IN CHATGPT", "Unlike Academy · prove del 21/10/2026", "",
     "COME SI USA",
     "1 Apri una chat nuova in ChatGPT e allega la foto",
     "2 Incolla la frase di base e al posto di [COMANDO] scrivi uno dei comandi qui sotto (un comando alla volta, poi li combini)",
     "3 Se non ti riconosci, usa la frase «Se non ti somiglia»",
     "I comandi non sono ufficiali: sono parole che ChatGPT capisce, la barra / non serve quasi mai", "",
     "════════ LE FRASI DI BASE ════════"]
for k, b in BASI.items():
    r += ["", f"▸ {b['nome'].upper()} · {b['quando']}", b["testo"]]
r += ["", "▸ SE NON TI SOMIGLIA", NON_SOMIGLIA, "",
      "▸ DA AGGIUNGERE IN FONDO (per le copertine)", "Lascia libero lo spazio in alto per il titolo, senza scritte dentro l'immagine", "",
      "▸ SE IL PRODOTTO È CAMBIATO", "Il prodotto è cambiato: riparti dalla foto originale, non modificare forma, colori né scritte e applica un comando alla volta", "",
      "════════ I COMANDI ════════"]
for k, s in SEZIONI.items():
    r += ["", f"▸ {TIT[k]} · frase consigliata: {BASI[s['base']]['nome']}"] + [f"{c} · {d}" for c, d in s["comandi"]]
r += ["", f"════════ LE {len(RICETTE)} RICETTE (più comandi nella stessa frase) ════════"]
for k, x in RICETTE.items():
    r += ["", f"▸ {x['titolo'].upper()} · frase: {BASI[x['base']]['nome']}", " ".join(x["comandi"]), x["testo"]]
r += ["", "Regole nostre: resti tu, mai un avatar · un comando alla volta · le scritte dentro l'immagine controllale sempre, i testi veri in Canva · foto di altre persone solo con il loro permesso · prima prepari la frase, poi generi: ogni scatto sbagliato è un limite consumato", "",
      "Quando hai una prova che ti piace, salva prima (foto di partenza) e dopo (risultato) col nome del comando senza barra, per esempio headshot-prima.jpg e headshot-dopo.jpg: le mettiamo nel sito accanto al comando"]
# Il file per il telefono di Gemma sta su Drive (club-e-lanci/RISORSE-LIMITI-COMANDI-TEMPLATE): fuori da Drive, per esempio nel repo,
# la cartella non c'è e il testo si scrive accanto a questo file (o dove dici con: python3 testo-telefono.py <file.txt>)
drive = os.path.join(HERE, "..", "..", "..", "club-e-lanci", "RISORSE-LIMITI-COMANDI-TEMPLATE")
if len(sys.argv) > 1:
    out = sys.argv[1]
elif os.path.isdir(drive):
    out = os.path.join(drive, "GPT-comandi-per-il-telefono.txt")
else:
    out = os.path.join(HERE, "GPT-comandi-per-il-telefono.txt")
open(out, "w", encoding="utf-8").write("\n".join(r) + "\n")
print("scritto", os.path.abspath(out))
