#!/usr/bin/env python3
"""Aggiunge un comando alla pagina gpt con UN comando (05/12/2026): scrive in dati.py, porta la prova, ricostruisce, controlla

  python3 aggiungi.py /70s "tu negli anni 70, con colori, look e atmosfera dell'epoca" trend
  python3 aggiungi.py /70s "descrizione" trend --prova risultato.png --partenza-ok      prova nata dalla foto di partenza del sito
  python3 aggiungi.py /70s "descrizione" trend --prova risultato.png --prima foto.png   prova nata da un'altra foto (serve il permesso di chi è ritratto)
  python3 aggiungi.py /70s "descrizione" trend --pr                                     poi fa ramo, commit, push e pull request (serve gh)

Sezioni: profilo, copertine, prodotto, trend, schemi, luce, parole (le parole senza barra si scrivono senza /)
Non pubblica mai su main: con --pr apre una pull request e la approva Gemma
Per più comandi lancialo più volte, una pull request per volta
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from percorsi import SITO  # noqa: E402
from dati import SEZIONI  # noqa: E402

EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️⬀-⯿♡♥❤❣]")


def esci(msg):
    print("ERRORE:", msg)
    sys.exit(1)


def idc(cmd):
    return re.sub(r"[^a-z0-9]", "", cmd.lower())


def arg(nome):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv and sys.argv.index(nome) + 1 < len(sys.argv) else None


def esegui(cmd, **kw):
    return subprocess.run(cmd, cwd=SITO, text=True, capture_output=True, **kw)


def main():
    pos = [a for a in sys.argv[1:] if not a.startswith("--") and a not in (arg("--prova"), arg("--prima"))]
    if len(pos) != 3:
        sys.exit(__doc__)
    cmd, desc, sez = pos[0].strip(), pos[1].strip(), pos[2].strip().lower()
    if sez not in SEZIONI:
        esci(f"sezione sconosciuta «{sez}»: scegli tra {', '.join(SEZIONI)}")
    if sez != "parole" and not cmd.startswith("/"):
        esci("il comando inizia con la barra, per esempio /70s (solo la sezione «parole» è senza barra)")
    if sez == "parole" and cmd.startswith("/"):
        esci("nella sezione «parole» il comando si scrive senza barra")
    if not re.fullmatch(r"/?[a-z0-9][a-z0-9' -]*", cmd):
        esci("il comando è in minuscolo, senza accenti né segni (solo lettere, numeri, apostrofo, trattino corto e spazio)")
    gia = [k for k, s in SEZIONI.items() if any(c.lower() == cmd.lower() for c, _ in s["comandi"])]
    if gia:
        esci(f"{cmd} c'è già nella sezione «{gia[0]}»")
    if "—" in desc or "–" in desc or EMOJI.search(desc) or desc.endswith("."):
        esci("la descrizione non ha trattini lunghi, cuori, emoji né punto finale")
    if not desc:
        esci("manca la descrizione")
    prova, prima, partenza_ok = arg("--prova"), arg("--prima"), "--partenza-ok" in sys.argv
    if prova and not (prima or partenza_ok):
        esci("la prova deve nascere dalla foto di partenza del sito (prove/partenza-tu.jpg, o partenza-prodotto.jpg per il prodotto): "
             "conferma con --partenza-ok. Se nasce da un'altra foto, passa anche la foto con --prima (serve il permesso di chi è ritratto, e decide Gemma)")
    for f in (prova, prima):
        if f and not os.path.isfile(f):
            esci(f"non trovo il file {f}")
    if prima and not prova:
        esci("--prima serve solo insieme a --prova")
    fai_pr = "--pr" in sys.argv
    if fai_pr:
        if not os.path.isdir(os.path.join(SITO, ".git")):
            esci("--pr funziona dentro il clone del repo gpt")
        if esegui(["git", "status", "--porcelain"]).stdout.strip():
            esci("ci sono modifiche non salvate nel repo: parti da un clone pulito (git checkout main && git pull)")
        if esegui(["git", "rev-parse", "--abbrev-ref", "HEAD"]).stdout.strip() != "main":
            esci("per --pr parti da main (git checkout main && git pull)")
        esegui(["git", "pull", "--ff-only"])

    # 1. dati.py: la riga in fondo alla lista dei comandi della sezione
    p = os.path.join(HERE, "dati.py")
    righe = open(p, encoding="utf-8").read().split("\n")
    inizio = next((i for i, r in enumerate(righe) if r.startswith(f'    "{sez}": dict(')), None)
    if inizio is None:
        esci(f"non trovo la sezione {sez} in dati.py")
    fine = next((i for i in range(inizio, len(righe)) if righe[i] == "        ],"), None)
    if fine is None:
        esci("non trovo la fine della lista dei comandi in dati.py")
    import json
    righe.insert(fine, f"            ({json.dumps(cmd, ensure_ascii=False)}, {json.dumps(desc, ensure_ascii=False)}),")
    open(p, "w", encoding="utf-8").write("\n".join(righe))
    print(f"dati.py: aggiunto {cmd} in «{sez}»")

    # 2. la prova (se c'è)
    if prova:
        tmp = tempfile.mkdtemp(prefix="gpt-prova-")
        try:
            shutil.copyfile(prova, os.path.join(tmp, f"{idc(cmd)}-dopo{os.path.splitext(prova)[1].lower()}"))
            if prima:
                shutil.copyfile(prima, os.path.join(tmp, f"{idc(cmd)}-prima{os.path.splitext(prima)[1].lower()}"))
            r = subprocess.run([sys.executable, os.path.join(HERE, "importa-prove.py"), tmp], text=True, capture_output=True,
                               env={**os.environ, "SITO_GPT": SITO})
            print(r.stdout.strip() or r.stderr.strip())
            if r.returncode:
                sys.exit(1)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    # 3. ricostruisce e controlla
    ctl = [sys.executable, os.path.join(HERE, "tutto.py")] + (["--senza-browser"] if "--senza-browser" in sys.argv else [])
    r = subprocess.run(ctl, text=True)
    if r.returncode:
        esci("tutto.py ha trovato dei problemi: correggi (di solito la descrizione) e rilancia. Le modifiche a dati.py sono già scritte")
    git = esegui(["git", "status", "--short"])
    if git.returncode == 0:
        print("\nFile cambiati:\n" + git.stdout)

    # 4. pull request
    if fai_pr:
        ramo = "comando-" + (idc(cmd) or "nuovo")
        for c in (["git", "checkout", "-b", ramo], ["git", "add", "-A"], ["git", "commit", "-m", f"Comando nuovo: {cmd}"], ["git", "push", "-u", "origin", ramo]):
            r = esegui(c)
            if r.returncode:
                esci(f"{' '.join(c)}: {r.stderr.strip()}")
        corpo = (f"Cosa aggiungo: {cmd} nella sezione «{sez}»\n"
                 f"Prova: {'sì, nata dalla foto di partenza del sito' if prova and not prima else 'sì, con la sua foto di partenza (-prima): serve il permesso di chi è ritratto' if prova else 'no, senza prova'}\n"
                 "tutto.py: TUTTO A POSTO")
        r = esegui(["gh", "pr", "create", "--title", f"Comando nuovo: {cmd}", "--body", corpo])
        print(r.stdout.strip() or r.stderr.strip())
        if r.returncode:
            sys.exit(1)
        print("\nFatto: manda a Gemma il link della pull request e aspetta, non si pubblica da solo")


if __name__ == "__main__":
    main()
