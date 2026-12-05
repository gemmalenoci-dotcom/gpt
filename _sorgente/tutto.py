#!/usr/bin/env python3
"""Un solo comando per il sito gpt: costruisce, controlla i testi, prova il sito a 5 larghezze e il clic dei chip (05/12/2026)

  python3 tutto.py                 costruisce le pagine nel sito, poi testi.py + controlla.py + prova-chip.py
  python3 tutto.py --confronta     NON tocca niente: costruisce in una copia temporanea e dice se le pagine del sito sono quelle
                                   che il sorgente produce (identiche = il sorgente è fedele; file diversi = cosa cambierebbe)
  python3 tutto.py --senza-browser salta controlla.py e prova-chip.py (solo build e testi.py)

Dove sta il sito: vedi percorsi.py. Il browser serve solo per i controlli: Playwright + Google Chrome
  (se Playwright non è nel Python che lanci tutto.py, prova ~/Unlike-motori/venv/bin/python; altrimenti: pip install playwright)
Esce con 0 se è tutto a posto, 1 se un controllo trova un problema
"""
import filecmp
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from percorsi import SITO  # noqa: E402

IGNORA = {".git", "_sorgente", "__pycache__", ".DS_Store", ".github"}


def esegui(cmd, env=None, mostra=True):
    r = subprocess.run(cmd, cwd=HERE, env={**os.environ, **(env or {})}, capture_output=True, text=True)
    if mostra:
        print((r.stdout + r.stderr).rstrip())
    return r


def confronta_alberi(a, b, prefisso=""):
    """Elenco dei file diversi o presenti da una parte sola (a = sito vero, b = sito appena costruito in copia)"""
    c = filecmp.dircmp(a, b, ignore=list(IGNORA))
    diversi = [prefisso + f for f in c.left_only + c.right_only]
    for f in c.common_files:  # dircmp confronta in modo «veloce» (data e dimensione): qui serve il contenuto
        if not filecmp.cmp(os.path.join(a, f), os.path.join(b, f), shallow=False):
            diversi.append(prefisso + f)
    for sub in c.common_dirs:
        diversi += confronta_alberi(os.path.join(a, sub), os.path.join(b, sub), prefisso + sub + "/")
    return sorted(diversi)


def confronta():
    tmp = tempfile.mkdtemp(prefix="gpt-confronto-")
    try:
        copia = os.path.join(tmp, "sito")
        shutil.copytree(SITO, copia, ignore=shutil.ignore_patterns(*IGNORA))
        r = esegui([sys.executable, os.path.join(HERE, "build.py"), "--sito", copia], mostra=False)
        if r.returncode:
            print(r.stdout + r.stderr)
            return 1
        diversi = confronta_alberi(SITO, copia)
        if not diversi:
            print(f"IDENTICO: il sorgente produce esattamente le pagine di {SITO}")
            return 0
        print(f"DIVERSI ({len(diversi)} file): la build produrrebbe pagine diverse da quelle di {SITO}")
        for d in diversi:
            print("  ", d)
        return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def python_con_playwright():
    for py in (sys.executable, os.path.expanduser("~/Unlike-motori/venv/bin/python")):
        if os.path.exists(py) and subprocess.run([py, "-c", "import playwright"], capture_output=True).returncode == 0:
            return py
    return None


def porta_libera():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def controlli_browser():
    py = python_con_playwright()
    if not py:
        print("SALTATI i controlli nel browser: manca Playwright (pip install playwright), restano build e testi")
        return None
    porta = porta_libera()
    server = subprocess.Popen([sys.executable, os.path.join(HERE, "servi.py"), SITO, str(porta)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shots = tempfile.mkdtemp(prefix="gpt-shots-")
    esito = 0
    try:
        for _ in range(50):  # aspetta che il server risponda
            try:
                socket.create_connection(("127.0.0.1", porta), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.1)
        env = {"PORTA": str(porta), "SHOTS": shots}
        print("\n== controlla.py: 5 pagine a 5 larghezze (scorrimento, uscite, sovrapposizioni, contrasti, console)")
        r = esegui([py, os.path.join(HERE, "controlla.py")], env, mostra=False)
        righe = (r.stdout + r.stderr).splitlines()
        ok = [x for x in righe if re.fullmatch(r"\d+ \S+\.html OK", x)]
        altro = [x for x in righe if x.strip() and x not in ok]
        print(f"   {len(ok)} controlli su 25 senza problemi")
        for x in altro:
            print("   ", x[:240])
        if len(ok) != 25 or r.returncode:
            esito = 1
        print("\n== prova-chip.py: clic dei chip, frasi, ricette, prove, console")
        r = esegui([py, os.path.join(HERE, "prova-chip.py")], env)
        if r.returncode:
            esito = 1
        print(f"\n(schermate dei controlli, se servono: {shots})")
    finally:
        server.terminate()
    return esito


def main():
    if "--confronta" in sys.argv:
        sys.exit(confronta())
    print(f"== build.py nel sito: {SITO}")
    r = esegui([sys.executable, os.path.join(HERE, "build.py")])
    if r.returncode:
        sys.exit(1)
    print("\n== testi.py: trattini lunghi, cuori, emoji, punti a fine frase")
    esito = esegui([sys.executable, os.path.join(HERE, "testi.py")]).returncode
    if "--senza-browser" not in sys.argv:
        e = controlli_browser()
        esito = esito or (e or 0)
    print("\nTUTTO A POSTO" if not esito else "\nCI SONO PROBLEMI: leggi sopra")
    sys.exit(1 if esito else 0)


if __name__ == "__main__":
    main()
