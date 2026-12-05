"""I passi che prima si facevano DOPO la build e che ora fa build.py da solo (05/12/2026)

1. striscia in alto (live gratuita, poi torna da sola a Stratego)   era _scripts-comuni/striscia_live.py
2. cancello mail per chi arriva da TikTok e da Instagram              era _scripts-comuni/applica_tiktok_mail.py e il tag a mano di Instagram
3. pagina corta /tiktok e copia dei due file JavaScript in assets/

Il formato è IDENTICO a quello che è online (verificato con build in cartella pulita e confronto con il repo):
non si cambia a occhio, si cambia qui e si controlla con  python3 tutto.py --confronta
Dati pubblici: gli id dei moduli MailerLite compaiono già nel codice della pagina, non sono chiavi segrete.
"""
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
COMUNI = os.path.join(HERE, "comuni")

# ------------------------------------------------------------------ 1. striscia della live
# "live"     = la striscia della live con il suo avviso (com'è online oggi; dopo SCADENZA il browser rimette da solo Stratego)
# "stratego" = solo la striscia normale «Stratego è uscito», senza live
# Per una live nuova: cambiare TESTO, URL e SCADENZA_JS qui sotto, poi tutto.py e pull request
STRISCIA = "live"
TESTO = "<b>Live gratuita</b> giovedì 26/11 alle 19:30 · ti mostriamo Stratego dal vivo · <u>Iscriviti</u>"
URL = "https://black.unlikeacademy.it/?utm_source=gpt&amp;utm_medium=striscia&amp;utm_campaign=bf26"
SCADENZA_JS = "Date.UTC(2026,10,26,18,30)"   # 26/11/2026 19:30 ora italiana = 18:30 UTC (in JS i mesi partono da 0: novembre = 10)
STRATEGO_TESTO = "<b>Novità</b> · Stratego è uscito · <u>Scoprilo</u>"
STRATEGO_HREF = "#stratego"
STRISCIA_BASE = f'<a class="strip" href="{STRATEGO_HREF}">{STRATEGO_TESTO}</a>'


def striscia(pagina):
    """Sostituisce la striscia di Stratego della pagina con quella della live (se STRISCIA == 'live')"""
    if STRISCIA != "live":
        return pagina
    if STRISCIA_BASE not in pagina:
        raise SystemExit("passi.striscia: la striscia di Stratego non è nella pagina, controllare top() in build.py")
    nuova = (f'<a class="strip" data-live href="{URL}" target="_blank" rel="noopener">{TESTO}</a>'
             "<script data-striscia>(function(){if(Date.now()<" + SCADENZA_JS + ")return;"
             "var s=document.querySelector('a[data-live]');if(!s)return;"
             f"s.href='{STRATEGO_HREF}';s.removeAttribute('target');s.innerHTML='{STRATEGO_TESTO}';" + "})()</script>")
    return pagina.replace(STRISCIA_BASE, nuova, 1)


# ------------------------------------------------------------------ 2. cancello mail (solo home)
# Compare solo con utm_source=tiktok (finestra) o utm_source=instagram&utm_medium=dm (scheda che sfuma la pagina)
PROMESSA_TT = "La risorsa si apre subito. Poi ti scriviamo con l'invito al Club gratuito di Unlike Academy e con le novità"
ENDPOINT_TT = "https://assets.mailerlite.com/jsonp/2697895/forms/204200244931463090/subscribe"   # gruppo «TikTok · risorse»
PROMESSA_IG = "Ti mandiamo i comandi anche per email, con l'invito al Club gratuito di Unlike Academy e le novità"
ENDPOINT_IG = "https://assets.mailerlite.com/jsonp/2697895/forms/204645608398522045/subscribe"   # gruppo «IG · GPT»

TAG_TIKTOK = ('<script src="assets/accesso-tiktok.js?v=4" data-risorsa="gpt" data-fonte="GPT" data-em="si apre la guida" '
              f'data-bottone="Apri la guida" data-promessa="{PROMESSA_TT}" data-endpoint="{ENDPOINT_TT}"></script>\n')
TAG_INSTAGRAM = ('<script src="assets/accesso-instagram.js?v=2" data-risorsa="gpt" data-fonte="GPT" data-em="continua con i comandi" '
                 f'data-bottone="Continua" data-promessa="{PROMESSA_IG}" data-endpoint="{ENDPOINT_IG}"></script>\n')


def cancello(home):
    if "</body>" not in home:
        raise SystemExit("passi.cancello: manca </body> nella home")
    return home.replace("</body>", TAG_TIKTOK + TAG_INSTAGRAM + "</body>", 1)


# ------------------------------------------------------------------ 3. file di appoggio
REDIRECT = """<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{titolo}</title>
<link rel="canonical" href="https://{dominio}/">
<meta http-equiv="refresh" content="0;url=../?utm_source=tiktok&amp;utm_medium=commento&amp;utm_campaign={risorsa}">
<script>location.replace('../?utm_source=tiktok&utm_medium=commento&utm_campaign={risorsa}'+location.hash)</script>
<style>body{{font-family:system-ui,sans-serif;background:#F3F2EE;color:#3B3638;display:flex;min-height:100vh;align-items:center;justify-content:center;margin:0}}a{{color:#CD2471;font-weight:700}}</style>
<script src="https://academy.unlikeacademy.it/traccia.js?v=1" defer data-risorsa="{risorsa}"></script>
</head>
<body>
<p><a href="../?utm_source=tiktok&amp;utm_medium=commento&amp;utm_campaign={risorsa}">{bottone}</a></p>
</body>
</html>
"""


def file_di_appoggio(out, home, dominio):
    """Copia i due JavaScript del cancello in assets/ e scrive tiktok/index.html (l'indirizzo corto <sito>/tiktok)"""
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    for js in ("accesso-tiktok.js", "accesso-instagram.js"):
        shutil.copyfile(os.path.join(COMUNI, js), os.path.join(out, "assets", js))
    titolo = re.search(r"<title>(.*?)</title>", home, re.S).group(1).strip()
    os.makedirs(os.path.join(out, "tiktok"), exist_ok=True)
    with open(os.path.join(out, "tiktok", "index.html"), "w", encoding="utf-8") as f:
        f.write(REDIRECT.format(titolo=titolo, dominio=dominio, risorsa="gpt", bottone="Apri la guida"))
