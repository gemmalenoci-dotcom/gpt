# Costruisce il sito gpt.unlikeacademy.it (20/10/2026): pagine, robots, sitemap, prove.json e, dal 05/12/2026, anche tutto
# quello che prima si faceva dopo: striscia della live, cancello mail TikTok e Instagram, pagina /tiktok, kit di riconoscimento.
# Il risultato è IDENTICO alle pagine online: si può rilanciare sopra il repo senza perdere niente (python3 tutto.py --confronta lo prova)
# Dove scrive: vedi percorsi.py (nel repo il sito è la cartella madre di _sorgente/, su Drive è ../gpt) · --sito <cartella> per cambiarlo
# Uso: python3 build.py   · poi controlla.py (sovrapposizioni a 5 larghezze), prova-chip.py (copia, console) e testi.py (regole di scrittura)
#      oppure, tutto in un colpo: python3 tutto.py
# I testi stanno qui e in dati.py: non si modificano gli html a mano
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dati import BASI, NON_SOMIGLIA, SEZIONI, RICETTE, PAGINE, conta  # noqa: E402

if "--sito" in sys.argv:  # build in un'altra cartella (prove, confronti): deve essere letto prima di importare percorsi
    os.environ["SITO_GPT"] = sys.argv[sys.argv.index("--sito") + 1]
import percorsi  # noqa: E402
import passi  # noqa: E402
OUT = percorsi.SITO
import prove as _prove  # noqa: E402
DOM = "https://gpt.unlikeacademy.it"
DATA = "2026-10-20"
N = conta()

# ------------------------------------------------------------------ link con UTM
NUMERI = {3: 'Tre', 4: 'Quattro', 5: 'Cinque', 6: 'Sei'}


def U(base, medium, frag=""):
    return f"{base}?utm_source=gpt&amp;utm_medium={medium}&amp;utm_campaign=gpt{frag}"

STRATEGO = "https://stratego.social/"
CLUB = "https://entra.unlikeacademy.it/"
ACADEMY = "https://academy.unlikeacademy.it/"
AIGRATIS = "https://aigratis.unlikeacademy.it/"
CERVELLO = "https://cervello.unlikeacademy.it/"
EXT = 'target="_blank" rel="noopener"'
LOGIN = '<a class="login" href="https://club.unlikeacademy.it/sign_in" target="_blank" rel="noopener">Login</a>'

def carica_prove():
    """Rifà prove/prove.json dai file in gpt/prove e lo legge: serve alla home (foto vere nell'apertura e mosaico)"""
    _prove.main()
    return json.load(open(os.path.join(OUT, "prove", "prove.json"), encoding="utf-8"))


PROVE = {"partenza": {}, "prove": {}}

E = lambda s: html.escape(s, quote=False)      # testo
A = lambda s: html.escape(s, quote=True)       # attributo


def idc(cmd):
    """Nome del file delle prove: il comando senza barra e senza segni (es. /headshot -> headshot)"""
    return re.sub(r"[^a-z0-9]", "", cmd.lower())


# ------------------------------------------------------------------ pezzi comuni
def head(titolo, desc, file, og_titolo, og_desc):
    canon = DOM + "/" + ("" if file == "index.html" else file)
    basi_json = json.dumps({k: v["testo"] for k, v in BASI.items()}, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titolo} · Unlike Academy</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{og_titolo}">
<meta property="og:description" content="{og_desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOM}/assets/img/og-gpt.jpg">
<meta property="og:locale" content="it_IT">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/logo/favicon.png">
<link rel="apple-touch-icon" href="assets/logo/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/open-sauce-sans-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/stile.css?v=1">
<link rel="stylesheet" href="assets/gpt.css?v=1">
<script>window.BASI={basi_json}</script>
<script src="https://academy.unlikeacademy.it/traccia.js?v=1" defer data-risorsa="gpt"></script>
</head>
<body>
"""


def top(file, ancora=None):
    home = file == "index.html"
    logo = '<img src="assets/logo/logo.webp" alt="Unlike Academy" width="768" height="158">'
    if home:
        acc = '<a class="acc" href="#vai"><span>Hai fretta?</span> <b>Vai ai comandi</b></a>'
        header = f'<header class="wrap hd">\n  {logo}\n  <div class="dx">{acc}{LOGIN}</div>\n</header>'
    else:
        header = f'<header class="wrap stretta hd">\n  <a href="index.html">{logo}</a>\n  <div class="dx"><a class="acc" href="index.html"><b>&larr; Tutti i comandi</b></a>{LOGIN}</div>\n</header>'
    return f"""<a class="strip" href="#stratego"><b>Novità</b> · Stratego è uscito · <u>Scoprilo</u></a>

{header}

<main>
"""


def nav4(attiva):
    voci = [("foto-profilo.html", "1", "Foto profilo"), ("copertine.html", "2", "Copertine"),
            ("prodotto.html", "3", "Prodotto"), ("trend-schemi-luce.html", "4", "Trend, schemi, luce")]
    out = '<nav class="nav5" aria-label="Le quattro pagine">'
    for f, n, t in voci:
        cls = ' class="on" aria-current="page"' if f == attiva else ""
        out += f'<a href="{f}"{cls}><b>{n}</b>{t}</a>'
    return out + "</nav>"


def hero_int(attiva, kicker, h1, lead, meta, extra=""):
    m = "".join(f"<span><i>{a}</i> {b}</span>" for a, b in meta)
    return f"""<section class="hero int">
  <div class="wrap stretta">
    {nav4(attiva)}
    <span class="kicker">{kicker}</span>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="meta">{m}</div>
    {extra}
  </div>
</section>
"""


def prossima(href, testo, lnk=""):
    l = f'<p class="lnk">{lnk}</p>' if lnk else ""
    return f'<div class="prossima"><a class="btn" href="{href}">{testo} <span class="ar">&rarr;</span></a>{l}</div>'


def fine(href, testo, lnk=""):
    return f'<section class="int-sec pros"><div class="wrap stretta">{prossima(href, testo, lnk)}</div></section>\n'


def dopo_foto(medium):
    return f"""<section class="sec dopo-sec" id="dopo">
  <div class="wrap">
    <span class="eyebrow rosa">Dopo la foto</span>
    <h2 class="sh">La foto è fatta, <em>e adesso?</em></h2>
    <p class="lead">Le altre risorse gratuite, nell'ordine in cui di solito servono</p>
    <ul class="dopo">
      <li><a href="{U(AIGRATIS, medium + '-claude')}" {EXT}><small>Guida gratuita</small><b>CLAUDE</b><span>Il testo che accompagna la foto: caption, idee e ganci a partire dalla tua scheda</span></a></li>
      <li><a href="{U(CERVELLO, medium + '-cervello')}" {EXT}><small>Guida gratuita</small><b>CERVELLO</b><span>Cinque esercizi per sapere cosa dire e a chi, prima di scegliere come mostrarti</span></a></li>
      <li><a href="{U(CLUB + 'template/', medium + '-template')}" {EXT}><small>Nel Club gratuito</small><b>TEMPLATE</b><span>Le tue foto dentro caroselli, storie e copertine già impaginati, da aprire in Canva</span></a></li>
    </ul>
  </div>
</section>
"""


def stbanner(medium, testo):
    return f"""<section id="stratego" class="int-sec"><div class="wrap stretta">
  <div class="stbanner">
    <div>
      <span class="eyebrow">Già disponibile</span>
      <img class="wm" src="assets/stratego/stratego-wordmark-bianco.png" alt="Stratego" width="800" height="179">
      <p>{testo}</p>
      <a class="btn" href="{U(STRATEGO, medium)}" {EXT}>Scopri Stratego <span>&rarr;</span></a>
    </div>
    <img class="mago" src="assets/stratego/mascotte.png" alt="" width="390" height="420" loading="lazy">
  </div>
</div></section>
"""


def academy_box(medium):
    return f"""<section class="sec team academy">
  <div class="wrap">
    <div class="box">
      <div>
        <span class="eyebrow rosa">Gratis, senza carta di credito</span>
        <h2 class="sh">Entra nell'<em>Unlike Academy</em></h2>
        <p class="lead">I comandi sono tuoi. Dentro l'Unlike Academy trovi il resto, e puoi cominciare dal corso gratuito. I piani a pagamento sono facoltativi e si annullano quando vuoi, tornando al gratuito</p>
        <div class="btns"><a class="btn" href="{U(CLUB, medium + '-academy')}" {EXT}>Entra gratis nell'Academy <span class="ar">&rarr;</span></a></div>
        <p class="micro">Ti registri con nome, email e password e sei dentro. Se prima vuoi vedere i piani, <a href="{U(ACADEMY, medium + '-academy')}" {EXT}>sono qui</a></p>
      </div>
      <ul>
        <li><span class="ic"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9.2l5 2.8-5 2.8z"/></svg></span><span><b>Il corso gratuito</b>From Zero to Visible: dal metodo fino al primo montaggio in CapCut</span></li>
        <li><span class="ic"><svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.2l1.1-4.7A8 8 0 1 1 21 12z"/></svg></span><span><b>La community</b>Ci si presenta, si fanno domande, si condividono i risultati. In più una bacheca per trovare o offrire collaborazioni</span></li>
        <li><span class="ic"><svg viewBox="0 0 24 24"><path d="M4 19V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v13l-4-2.5L12 19l-4-2.5z"/><path d="M8 9h8M8 12.5h5"/></svg></span><span><b>Unlike-pedia e risorse</b>Le novità di Instagram e TikTok, articoli, lezioni sui casi studio e kit per chi fa la social media manager</span></li>
      </ul>
    </div>
  </div>
</section>
"""


def chiusura(medium, file):
    return (dopo_foto(medium)
            + stbanner(medium, "Una bella foto non basta se non sai cosa pubblicare: <b>Stratego</b> ti fa le domande delle nostre consulenze e costruisce la strategia social e il piano editoriale del mese")
            + academy_box(medium))


def bottom():
    return f"""</main>

<footer><div class="wrap">
  <p>Una risorsa di <a href="{U(CLUB, 'footer')}">Unlike Academy</a> · una foto, una frase, un comando</p>
  <p>I comandi di questo sito non sono ufficiali: sono parole che ChatGPT capisce, non un linguaggio garantito da OpenAI</p>
  <p>© 2026 Unlike</p>
</div></footer>

<script src="assets/pagina.js?v=1"></script>
</body>
</html>
"""


# ------------------------------------------------------------------ componenti dei comandi
def testo_con(tpl, cmd):
    """Anteprima statica (poi la rifà pagina.js): il comando evidenziato dentro la frase"""
    parti = E(tpl).split("[COMANDO]")
    return f'<span class="cm">{E(cmd)}</span>'.join(parti)


def cmdbox(sid):
    s = SEZIONI[sid]
    base = s["base"]
    primo = s["comandi"][0][0]
    bt = ""
    for k, b in BASI.items():
        bt += f'<button type="button" data-base="{k}" aria-pressed="{"true" if k == base else "false"}">{b["nome"]}</button>'
    nota = BASI[base].get("nota")
    chips = ""
    for cmd, desc in s["comandi"]:
        chips += (f'<button type="button" class="chip{" on" if cmd == primo else ""}" data-c="{A(cmd)}" data-id="{idc(cmd)}" aria-label="Copia la frase con {A(cmd)}">'
                  f'<span class="t"><code class="c">{E(cmd)}</code><span class="cp">Copia</span></span><span class="d">{E(desc)}</span></button>')
    return f"""<div class="cmdbox" id="box-{sid}" data-base="{base}" data-partenza="{s['partenza'] or ''}">
  <div class="cmdbar">
    <div class="bases" role="group" aria-label="Frase di base"><span class="lbl">Passo 2 · frase di base</span>{bt}</div>
    <div class="prev">
      <pre class="pv" tabindex="0" aria-label="Anteprima della frase che copi">{testo_con(BASI[base]['testo'], primo)}</pre>
      <button type="button" class="copy cp-prev">Copia la frase</button>
    </div>
    <p class="agg"{"" if nota else " hidden"}>{E(nota) if nota else ""}</p>
  </div>
  <p class="stepl"><b>Passo 3</b> Tocca un comando: la frase intera è già copiata, la incolli in ChatGPT con la foto</p>
  <div class="cmds">{chips}</div>
  <div class="pdbox" hidden><h3 class="titoletto">Prima e dopo</h3><div class="pdg"></div></div>
</div>"""


def ricetta(key):
    r = RICETTE[key]
    cc = '<span class="piu">+</span>'.join(f"<code>{E(c)}</code>" for c in r["comandi"])
    return f"""<div class="ricetta" data-id="ricetta{key}" data-partenza="{'tu' if r['base'] in ('uno', 'serie') else ('prodotto' if r['base'] == 'prodotto' else '')}" data-base="{r['base']}" data-c="{A(' '.join(r['comandi']))}">
  <div class="rt"><span class="no">Ricetta · frase «{BASI[r['base']]['nome']}»</span><h3>{r['titolo']}</h3><p>{r['testo']}</p><div class="cc">{cc}</div></div>
  <button type="button" class="copy cp-ric">Copia la ricetta</button>
</div>"""


def base_card(k, largo=False):
    b = BASI[k]
    return f"""<div class="base">
  <span class="no">{b['nome']}</span>
  <p class="q">{b['quando']}</p>
  <pre id="b-{k}">{E(b['testo'])}</pre>
  <div class="pact"><button type="button" class="copy" data-target="b-{k}">Copia la frase</button></div>
</div>"""


def non_somiglia():
    return f"""<div class="base largo">
  <span class="no">Se non ti somiglia</span>
  <p class="q">Rispondi in chat con questa frase: riparte dalla tua foto e cambia meno</p>
  <pre id="b-nonsomiglia">{E(NON_SOMIGLIA)}</pre>
  <div class="pact"><button type="button" class="copy" data-target="b-nonsomiglia">Copia la frase</button></div>
</div>"""


def blocco(sid, eyebrow, h2, lead, consiglio, extra=""):
    ric = ""
    for key, r in RICETTE.items():
        if r["sez"] == sid:
            ric += f'<h3 class="titoletto">Una ricetta</h3>{ricetta(key)}'
    return f"""<section class="int-sec" id="{sid}">
  <div class="wrap stretta">
    <span class="eyebrow{' rosa' if sid in ('copertine', 'trend', 'luce') else ''}">{eyebrow}</span>
    <h2>{h2}</h2>
    <p class="lead">{lead}</p>
    <div class="note azz">{consiglio}</div>
    {cmdbox(sid)}
    {ric}
    {extra}
  </div>
</section>
"""


# ------------------------------------------------------------------ HOME
CARTE = [
    ("profilo", "foto-profilo.html", "Foto profilo e personal brand",
     "Ritratti per profilo, sito e presentazioni, con luce e stile scelti da te"),
    ("copertine", "copertine.html", "Copertine e contenuti",
     "Copertine di Reel, anteprime, storie e serie di foto che stanno bene insieme"),
    ("prodotto", "prodotto.html", "Prodotto e offerta",
     "Foto del prodotto, mockup e annunci, senza cambiare forma né etichette"),
    ("trend", "trend-schemi-luce.html#trend", "Trend",
     "Gli effetti che girano: personaggio da collezione, miniatura, istantanea"),
    ("schemi", "trend-schemi-luce.html#schemi", "Schemi e infografiche",
     "Per i contenuti che spiegano: lavagna, schema, linea del tempo"),
    ("luce", "trend-schemi-luce.html#luce", "Luce, cinema e inquadratura",
     "Come cambia l'atmosfera quando cambi luce, lente e angolo"),
]
# quali risultati far vedere per primi in ogni sezione (poi l'ordine della sezione)
PREFERITI = {"profilo": ["personalbrand", "goldenhour", "bossvibe"], "copertine": ["magazinecover", "reelcover", "bookcover"]}


def prova_di(k):
    return (PROVE["prove"].get(k) or {}).get("dopo")


def anteprime(sid, n=3):
    """Le n anteprime di una sezione: prima i comandi che hanno una prova (immagine), poi, per riempire, i comandi senza prova (solo nome)"""
    cmds = [c for c, _ in SEZIONI[sid]["comandi"]]
    ordine = [c for k in PREFERITI.get(sid, []) for c in cmds if idc(c) == k] + cmds
    con, senza = [], []
    for c in ordine:
        if c in con or c in senza:
            continue
        (con if prova_di(idc(c)) else senza).append(c)
    return [(c, prova_di(idc(c))) for c in (con[:n] + senza)[:n]]


def tile_anteprima(c, f):
    if f:
        return f'<span class="pt"><img src="prove/{f}" alt="Il risultato con {E(c)}" loading="lazy"></span>'
    return f'<span class="pt txt"><code>{E(c)}</code></span>'


def vai_band():
    """Il rimando ai comandi, subito sotto l'apertura: ogni voce porta alla sua pagina"""
    voci = [(sid, href, tit, len(SEZIONI[sid]["comandi"])) for sid, href, tit, _ in CARTE]
    voci.append(("parole", "trend-schemi-luce.html#parole", "Parole senza la barra", len(SEZIONI["parole"]["comandi"])))
    li = ""
    for sid, href, tit, n in voci:
        a = anteprime(sid, 1)[0] if sid != "parole" else (None, None)
        th = f'<span class="th"><img src="prove/{a[1]}" alt="" loading="lazy"></span>' if a[1] else '<span class="th sl">/</span>'
        li += f'<li><a href="{href}">{th}<span class="tx"><b>{tit}</b><small>{n} comandi</small></span></a></li>'
    li += f'<li><a href="#ricette"><span class="th sl">+</span><span class="tx"><b>Ricette</b><small>{len(RICETTE)} combinazioni</small></span></a></li>'
    return f"""<section class="vai-band" id="vai" aria-label="Vai subito ai comandi">
  <div class="wrap">
    <p class="vb-t"><b>Vai subito ai comandi</b><span>Scegli cosa devi pubblicare: dentro ogni pagina trovi tutti i comandi, già pronti da copiare</span></p>
    <ul class="vb-g">{li}</ul>
  </div>
</section>
"""


def passo(n, titolo, lead, corpo, fascia=False, vai=None):
    pros = f'<p class="vai-passo"><a class="btn btn-linea" href="{vai[0]}">{vai[1]} <span class="ar">&darr;</span></a></p>' if vai else ""
    return f"""<section class="sec passo{' fascia' if fascia else ''}" id="passo-{n}">
  <div class="wrap">
    <div class="ph-head">
      <span class="num" aria-hidden="true">{n}</span>
      <div>
        <span class="eyebrow{'' if n % 2 else ' rosa'}">Passo {n} di 3</span>
        <h2 class="sh">{titolo}</h2>
        <p class="lead">{lead}</p>
      </div>
    </div>
    {corpo}
    {pros}
  </div>
</section>
"""


def corpo_passo1():
    part = PROVE["partenza"].get("tu")
    if part:
        fig = f'<figure class="p1foto"><img src="prove/{part}" alt="Una foto di partenza, nitida e con il viso in chiaro" loading="lazy"><figcaption>La foto di partenza di tutte le prove qui sotto</figcaption></figure>'
    else:
        fig = '<figure class="p1foto vuota"><span class="ph"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8.5" r="3.6"/><path d="M5 20c.8-3.6 3.6-5.6 7-5.6s6.2 2 7 5.6"/></svg></span><figcaption>La tua foto di partenza</figcaption></figure>'
    return f"""<div class="p1">
      <ul class="check">
        <li><b>Nitida, con il viso in chiaro</b> e luce uniforme, senza occhiali scuri né cappello</li>
        <li><b>Per un prodotto:</b> a fuoco, con forma ed etichetta ben visibili</li>
        <li><b>Allegata nella chat</b> di ChatGPT, nello stesso messaggio in cui incolli la frase</li>
        <li><b>Foto di altre persone,</b> clienti compresi, solo con il loro permesso</li>
      </ul>
      {fig}
    </div>"""


def corpo_passo3():
    cards = ""
    for sid, href, tit, desc in CARTE:
        n = len(SEZIONI[sid]["comandi"])
        prev = "".join(tile_anteprima(c, f) for c, f in anteprime(sid))
        cards += (f'<a class="sezc" href="{href}"><span class="prv">{prev}</span><span class="no">{n} comandi</span>'
                  f'<h3>{tit}</h3><p>{desc}</p><span class="vai">Apri i {n} comandi &rarr;</span></a>\n')
    return f"""<div class="sezg" id="sezioni">
{cards}    </div>
    <p class="lead" style="margin-top:22px">In più, nella pagina «Trend, schemi e luce», le <a class="sl" href="trend-schemi-luce.html#parole">parole che funzionano anche senza la barra</a>: angolo, inquadratura, lente e luce</p>
    <div class="ricette-t" id="ricette">
      <span class="eyebrow">Oppure una ricetta</span>
      <h3 class="rh">{NUMERI[len(RICETTE)]} combinazioni <em>già pronte</em></h3>
      <p class="lead">Quando un comando solo non basta: più comandi nella stessa frase, scelti per stare bene insieme</p>
      <div class="ricette">
        {''.join(ricetta(k) for k in RICETTE)}
      </div>
    </div>"""


def hero_chat():
    """La finestra di ChatGPT nell'apertura: con le foto vere di prova se ci sono, altrimenti il segnaposto"""
    part = PROVE["partenza"].get("tu")
    dopo = prova_di("personalbrand")
    if part and dopo:
        return f"""<div class="msg tu fotoallegata"><span class="ph foto"><img src="prove/{part}" alt="" width="44" height="54"></span><span><b>la tua foto</b>allegata, viso in chiaro</span></div>
          <div class="msg tu">Usa la foto allegata come riferimento<br>Mantieni il mio viso e le mie proporzioni<br>Applica l'effetto <span class="cm">/personalbrand</span></div>
          <span class="lbl si">Quello che ottieni</span>
          <div class="msg ai ok risultato"><img src="prove/{dopo}" alt="Il risultato con /personalbrand" width="96" height="122"><span>Stessa persona, in versione personal brand: se non ti riconosci, la buttiamo</span></div>"""
    return """<div class="msg tu fotoallegata"><span class="ph"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8.5" r="3.6"/><path d="M5 20c.8-3.6 3.6-5.6 7-5.6s6.2 2 7 5.6"/></svg></span><span><b>la tua foto</b>allegata, viso in chiaro</span></div>
          <div class="msg tu">Usa la foto allegata come riferimento<br>Mantieni il mio viso e le mie proporzioni<br>Applica l'effetto <span class="cm">/headshot</span></div>
          <span class="lbl si">Quello che ottieni</span>
          <div class="msg ai ok">La stessa persona, in versione ritratto da studio: se non ti riconosci, la buttiamo</div>"""


# i risultati da far vedere subito nella home, in quest'ordine (se ci sono le prove)
MOSAICO = ["personalbrand", "goldenhour", "magazinecover", "reelcover", "bookcover", "moodboard", "stickersheet", "doubleexposure", "bossvibe", "candidshot"]


def mosaico():
    part = PROVE["partenza"].get("tu")
    if not part:
        return ""
    pagina = {}
    for sid, s in SEZIONI.items():
        for c, _ in s["comandi"]:
            pagina.setdefault(idc(c), (sid, c))
    pagine = {"profilo": "foto-profilo.html", "copertine": "copertine.html", "prodotto": "prodotto.html",
              "trend": "trend-schemi-luce.html", "schemi": "trend-schemi-luce.html", "luce": "trend-schemi-luce.html"}
    scelti = [k for k in MOSAICO if prova_di(k) and k in pagina][:8]
    if len(scelti) < 8:  # la griglia deve restare piena: sotto gli 8 risultati non si mostra
        return ""
    tile = ""
    for k in scelti:
        sid, c = pagina[k]
        tile += (f'<a class="t" href="{pagine[sid]}#{sid}"><img src="prove/{prova_di(k)}" alt="Il risultato con {E(c)}" loading="lazy">'
                 f'<span>{E(c)}</span></a>')
    return f"""<section class="sec" id="prove">
  <div class="wrap">
    <span class="eyebrow rosa">Prove vere</span>
    <h2 class="sh">Dalla foto normale a <em>questo</em></h2>
    <p class="lead">Una sola foto di partenza e un comando alla volta: ecco cosa viene con le frasi di questo sito. Tocca un'immagine per andare al suo comando</p>
    <div class="mosaico">
      <figure class="orig"><img src="prove/{part}" alt="La foto di partenza" loading="lazy"><figcaption>La foto di partenza</figcaption></figure>
      {tile}
    </div>
  </div>
</section>
"""


def pagina_index():
    h = head("Una foto, una frase, un comando", f"{N} comandi per fare lavorare ChatGPT sulle tue foto: ritratti, copertine, prodotto, trend e schemi. Ogni clic copia la frase intera, già pronta da incollare. Gratis, da Unlike Academy",
             "index.html", "Una foto, una frase, un comando", f"{N} comandi per ChatGPT: scegli, copia la frase intera e incollala con la tua foto")
    h += top("index.html")
    h += f"""<section class="hero">
  <div class="wrap due">
    <div>
      <span class="eyebrow rosa">Gratis</span>
      <h1>Una foto, una frase, <mark>un comando</mark></h1>
      <p class="sub">Carichi la tua foto in ChatGPT, incolli la nostra frase di base e aggiungi una parola: ritratto, copertina, prodotto, trend. Qui trovi <b>{N} comandi già pronti</b>, e ogni clic copia la frase intera</p>
      <div class="btns">
        <a class="btn" href="#vai">Guarda tutti i comandi <span class="ar">&darr;</span></a>
        <a class="btn btn-linea" href="#passi">Come si usa, in 3 passi</a>
      </div>
    </div>
    <div class="visual">
      <div class="frame" aria-hidden="true">
        <div class="bar"><i></i><i></i><i></i><span>chatgpt.com</span></div>
        <div class="chat">
          <span class="lbl">Cosa mandi a ChatGPT</span>
          {hero_chat()}
        </div>
      </div>
      <div class="sticker"><b>{N} comandi</b><small>un clic e la frase è copiata</small></div>
    </div>
  </div>
</section>

{vai_band()}
{mosaico()}
<section class="sec passi-intro" id="passi">
  <div class="wrap">
    <span class="eyebrow">Come si usa</span>
    <h2 class="sh">Tre passi, <em>sempre gli stessi</em></h2>
    <ol class="stepper">
      <li><a href="#passo-1"><b>1</b><span>La tua foto</span></a></li>
      <li><a href="#passo-2"><b>2</b><span>La frase di base</span></a></li>
      <li><a href="#passo-3"><b>3</b><span>Il comando</span></a></li>
    </ol>
  </div>
</section>

{passo(1, "Scegli la tua <em>foto</em>", "Parti da una foto tua o del tuo prodotto: più è nitida, più il risultato ti somiglia", corpo_passo1(), vai=("#passo-2", "Vai al passo 2"))}
{passo(2, "Copia la <em>frase di base</em>", "Dice a ChatGPT di partire dalla tua foto e di non cambiarti i tratti. Scegli quella che serve e incollala insieme alla foto: dentro ogni sezione dei comandi la scegli con un tocco, e si compila da sola", f'<div class="basi" id="basi">{base_card("uno")}{base_card("serie")}{base_card("prodotto")}{base_card("tema")}</div>{non_somiglia()}', fascia=True, vai=("#passo-3", "Vai al passo 3"))}
{passo(3, "Scegli il <em>comando</em>", "Un comando è una parola che cambia l'effetto: ritratto, copertina, prodotto, trend. Sono tutti qui dentro, divisi in sei sezioni: apri quella che ti serve, tocca un comando e la frase intera è già copiata", corpo_passo3())}

<section class="sec fascia">
  <div class="wrap split">
    <div class="sticky">
      <span class="eyebrow rosa">Te lo dico subito</span>
      <h2 class="sh">Non sono comandi <em>ufficiali</em></h2>
    </div>
    <div>
      <div class="punto">
        <p>Quelli che trovi in giro come «comandi per ChatGPT» non sono un linguaggio segreto: sono parole che ChatGPT capisce e interpreta, come farebbe un fotografo a cui dici «fammi un ritratto da studio»</p>
        <p>Per questo la barra «/» non serve quasi mai: funziona anche scrivendo solo la parola. La teniamo perché si vede a colpo d'occhio dove comincia il comando</p>
        <p>E per questo il risultato cambia a ogni scatto: se uno non ti piace, si rifà. Quello che conta è la frase che gli dai prima, ed è quella del passo 2</p>
      </div>
      <p class="sotto"><span class="mano">resti tu, mai un avatar</span></p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <span class="eyebrow rosa">Le regole nostre</span>
    <h2 class="sh">Sei cose da tenere <em>sempre</em> a mente</h2>
    <div class="duecol">
      <ol class="passi rosa">
        <li><span><b>Resti tu.</b> Se in una foto non ti riconosci, l'hai spinta troppo: buttala. Un'immagine ricreata va bene, una versione di te che non ti somiglia no</span></li>
        <li><span><b>Un comando alla volta,</b> poi li combini. Così capisci cosa fa ciascuno, e dove si rovina il risultato</span></li>
        <li><span><b>Le scritte dentro l'immagine controllale sempre.</b> I testi veri mettili in Canva, ChatGPT sbaglia più spesso con le parole che con le facce</span></li>
      </ol>
      <ol class="passi rosa" style="counter-reset:passo 3">
        <li><span><b>Foto di altre persone, clienti compresi,</b> solo con il loro permesso</span></li>
        <li><span><b>Controlla le impostazioni di ChatGPT:</b> cosa succede alle tue foto (per esempio se vengono usate per addestrare i modelli) e quanti scatti ti dà il tuo piano</span></li>
        <li><span><b>Prima prepari la frase, poi generi:</b> ogni scatto sbagliato è un limite consumato</span></li>
      </ol>
    </div>
  </div>
</section>

{chiusura('home', 'index.html')}
"""
    h += bottom()
    return h


# ------------------------------------------------------------------ pagine interne
def pagina_profilo():
    h = head("Foto profilo e personal brand", f"{len(SEZIONI['profilo']['comandi'])} comandi per ChatGPT per ritratti che ti somigliano: studio, rivista, luce da finestra, scatto spontaneo. Ogni clic copia la frase intera",
             "foto-profilo.html", "Foto di te che ti somigliano", "Comandi per ChatGPT: ritratti per profilo e personal brand, con la frase già pronta")
    h += top("foto-profilo.html")
    h += hero_int("foto-profilo.html", "Pagina 1 · foto profilo e personal brand", "Foto di te che <em>ti somigliano</em>",
                  "Ritratti per il profilo, il sito, la presentazione: sempre la stessa persona, con luce e stile scelti da te. Parti dalla tua foto più nitida e vai un comando alla volta",
                  [("Comandi", str(len(SEZIONI["profilo"]["comandi"]))), ("Frase di base", "uno scatto o una serie"), ("Regola", "resti sempre tu")])
    h += blocco("profilo", "Scegli un comando", "Tocca per copiare, incolla <em>con la foto</em>",
                "Un clic sul comando copia la frase intera. La incolli in ChatGPT e alleghi la tua foto",
                "<b>Da dove partire:</b> la foto più nitida che hai, viso in chiaro, senza occhiali scuri né cappello. Prova prima <code>/headshot</code>: è il comando più prudente e ti dice subito se ChatGPT ti tiene riconoscibile",
                extra=non_somiglia())
    h += fine("copertine.html", "Copertine e contenuti", 'Oppure vai alle <a href="index.html#basi">frasi di base</a>')
    h += chiusura("profilo", "foto-profilo.html")
    h += bottom()
    return h


def pagina_copertine():
    h = head("Copertine e contenuti", f"{len(SEZIONI['copertine']['comandi'])} comandi per ChatGPT per copertine di Reel, anteprime, storie e serie di foto coerenti. Ogni clic copia la frase intera",
             "copertine.html", "Copertine e contenuti con ChatGPT", "Comandi per ChatGPT: copertine, anteprime, storie e serie di foto")
    h += top("copertine.html")
    h += hero_int("copertine.html", "Pagina 2 · copertine e contenuti", "Copertine e <em>contenuti</em>",
                  "Immagini pensate per quello che pubblichi: la copertina del Reel, l'anteprima, la storia, la serie di foto che sta bene insieme",
                  [("Comandi", str(len(SEZIONI["copertine"]["comandi"]))), ("Frase di base", "uno scatto o una serie"), ("Poi", "il titolo in Canva")])
    extra = f"""<div class="base largo">
  <span class="no">Da aggiungere in fondo alla frase</span>
  <p class="q">Se la copertina deve ospitare un titolo, lascia libero lo spazio e il testo lo metti tu</p>
  <pre id="b-spazio">Lascia libero lo spazio in alto per il titolo, senza scritte dentro l'immagine</pre>
  <div class="pact"><button type="button" class="copy" data-target="b-spazio">Copia la riga</button></div>
</div>
{non_somiglia()}"""
    h += blocco("copertine", "Scegli un comando", "Immagini che <em>reggono un titolo</em>",
                "Un clic sul comando copia la frase intera. La incolli in ChatGPT e alleghi la tua foto",
                "<b>Il titolo mettilo tu:</b> ChatGPT sbaglia più spesso con le scritte che con le facce. Chiedi un'immagine senza testo e le parole le aggiungi in Canva, nel font del tuo brand",
                extra=extra)
    h += fine("prodotto.html", "Prodotto e offerta")
    h += chiusura("copertine", "copertine.html")
    h += bottom()
    return h


def pagina_prodotto():
    h = head("Prodotto e offerta", f"{len(SEZIONI['prodotto']['comandi'])} comandi per ChatGPT per foto di prodotto, mockup e annunci, senza cambiare forma né etichette. Ogni clic copia la frase intera",
             "prodotto.html", "Prodotto e offerta con ChatGPT", "Comandi per ChatGPT: foto di prodotto, mockup e annunci, con la frase già pronta")
    h += top("prodotto.html")
    h += hero_int("prodotto.html", "Pagina 3 · prodotto e offerta", "Prodotto e <em>offerta</em>",
                  "Per mostrare quello che vendi: il prodotto, la confezione, la tua app, il tuo logo. Qui la foto di partenza è quella del prodotto, non la tua",
                  [("Comandi", str(len(SEZIONI["prodotto"]["comandi"]))), ("Frase di base", "un prodotto"), ("Controlla", "scritte e colori")])
    extra = """<div class="base largo">
  <span class="no">Se il prodotto è cambiato</span>
  <p class="q">Rispondi in chat con questa frase: riparte dalla foto e lascia il prodotto com'è</p>
  <pre id="b-prodotto-cambiato">Il prodotto è cambiato: riparti dalla foto originale, non modificare forma, colori né scritte e applica un comando alla volta</pre>
  <div class="pact"><button type="button" class="copy" data-target="b-prodotto-cambiato">Copia la frase</button></div>
</div>"""
    h += blocco("prodotto", "Scegli un comando", "Cambia l'ambiente, <em>non il prodotto</em>",
                "Un clic sul comando copia la frase intera. La incolli in ChatGPT e alleghi la foto del prodotto",
                "<b>Prima la foto giusta:</b> prodotto a fuoco, luce uniforme, etichetta leggibile. Con una buona foto di partenza ChatGPT cambia lo sfondo e lascia il prodotto com'è. Scritte e colori controllali sempre: sono la prima cosa che si altera",
                extra=extra)
    h += fine("trend-schemi-luce.html", "Trend, schemi e luce")
    h += chiusura("prodotto", "prodotto.html")
    h += bottom()
    return h


def pagina_trend():
    h = head("Trend, schemi e luce", f"{len(SEZIONI['trend']['comandi']) + len(SEZIONI['schemi']['comandi']) + len(SEZIONI['luce']['comandi'])} comandi per ChatGPT: gli effetti che girano, schemi e infografiche per i contenuti che spiegano, luce e inquadratura. Ogni clic copia la frase intera",
             "trend-schemi-luce.html", "Trend, schemi e luce con ChatGPT", "Comandi per ChatGPT: trend, infografiche, luce e inquadratura")
    h += top("trend-schemi-luce.html")
    anc = '<div class="ancore"><a href="#trend">Trend</a><a href="#schemi">Schemi e infografiche</a><a href="#luce">Luce e inquadratura</a><a href="#parole">Parole senza la barra</a></div>'
    h += hero_int("trend-schemi-luce.html", "Pagina 4 · trend, schemi e luce", "Trend, schemi e <em>luce</em>",
                  "Gli effetti che girano, i comandi per i contenuti che spiegano e quelli che cambiano l'atmosfera di qualsiasi foto",
                  [("Comandi", str(sum(len(SEZIONI[k]["comandi"]) for k in ("trend", "schemi", "luce")))), ("Sezioni", "tre, più le parole senza barra"), ("Regola", "resti sempre tu")], anc)
    h += blocco("trend", "Trend", "Gli effetti che girano, <em>riconoscibili</em>",
                "Un clic sul comando copia la frase intera. La incolli in ChatGPT e alleghi la tua foto",
                "<b>Qui non deve sembrare una foto:</b> deve far sorridere e farti riconoscere da chi ti conosce. Parti da una foto frontale, con luce uniforme. In giro trovi comandi con i nomi di marchi di giocattoli e bambole: qui non li usiamo, e non servono")
    h += blocco("schemi", "Schemi e infografiche", "Per i contenuti che <em>spiegano</em>",
                "Per un carosello, una slide o la copertina di un video: lo schema come immagine",
                "<b>Qui di solito non serve la tua foto:</b> la frase «Un tema» parte da un'idea. Tieni i testi brevi, perché ChatGPT sbaglia più spesso con quelli lunghi, e quelli veri mettili tu in Canva")
    h += blocco("luce", "Luce, cinema e inquadratura", "Come cambia l'<em>atmosfera</em>",
                "Questi comandi si aggiungono agli altri, non li sostituiscono",
                "<b>Prima scegli l'effetto</b> (un ritratto, una copertina), <b>poi aggiungi la luce.</b> Per combinarli basta scriverli uno dopo l'altro nella stessa frase")
    h += f"""<section class="int-sec" id="parole">
  <div class="wrap stretta">
    <span class="eyebrow">Senza la barra</span>
    <h2>Le parole che funzionano <em>anche da sole</em></h2>
    <p class="lead">Angolo, inquadratura, lente e luce: le parole di chi fotografa, che puoi scrivere senza la barra e aggiungere a qualsiasi comando</p>
    <div class="note azz">ChatGPT le capisce soprattutto in inglese, quindi qui restano in inglese. Si cliccano come i comandi</div>
    {cmdbox('parole')}
  </div>
</section>
"""
    h += fine("index.html#basi", "Le frasi di base e le ricette", 'Oppure torna alla <a href="index.html">home</a>')
    h += chiusura("trend", "trend-schemi-luce.html")
    h += bottom()
    return h


# ------------------------------------------------------------------ regola di Emilia: niente punto a fine frase
CAP = "A-ZÀÈÉÌÒÙ«\"("
def senza_punti(page):
    """Dentro il corpo della pagina (non nel head, non nei prompt): il punto che chiude una frase diventa
    un a capo, il punto finale di un blocco sparisce. I puntini e i numeri (8.000) restano"""
    i = page.find("<body>")
    testa, corpo = page[:i], page[i:]
    pezzi = re.split(r"(<pre\b.*?</pre>|<script\b.*?</script>)", corpo, flags=re.S)
    out = []
    for k, p in enumerate(pezzi):
        if k % 2:
            out.append(p)
            continue
        p = re.sub(r"(?<![.\d])\.((?:</[a-z0-9]+>)*)[ \t]*\n?[ \t]+((?:<[a-z][^>]*>)*)(?=[%s])" % CAP, r"\1<br>\2", p)
        p = re.sub(r"(?<![.\d])\.((?:</[a-z0-9]+>)*)(?=</(?:p|li|span|small|div|b|a)>|\s*\n|<br>)", r"\1", p)
        out.append(p)
    return testa + "".join(out)


# ------------------------------------------------------------------ scrittura dei file
PAGES = {
    "index.html": pagina_index,
    "foto-profilo.html": pagina_profilo,
    "copertine.html": pagina_copertine,
    "prodotto.html": pagina_prodotto,
    "trend-schemi-luce.html": pagina_trend,
}


def main():
    global PROVE
    os.makedirs(os.path.join(OUT, "prove"), exist_ok=True)
    PROVE = carica_prove()
    home = ""
    for nome, fn in PAGES.items():
        pagina = passi.striscia(senza_punti(fn()))          # striscia della live (passi.py)
        if nome == "index.html":
            pagina = passi.cancello(pagina)                  # cancello mail TikTok e Instagram, solo home
            home = pagina
        with open(os.path.join(OUT, nome), "w", encoding="utf-8") as f:
            f.write(pagina)
        print("scritta", nome)
    passi.file_di_appoggio(OUT, home, DOM.replace("https://", ""))   # assets/accesso-*.js e tiktok/index.html
    with open(os.path.join(OUT, "CNAME"), "w") as f:
        f.write(DOM.replace("https://", ""))   # senza a capo, com'è nel repo
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for nome in PAGES:
            url = DOM + "/" + ("" if nome == "index.html" else nome)
            f.write(f"  <url><loc>{url}</loc><lastmod>{DATA}</lastmod></url>\n")
        f.write("</urlset>\n")


if __name__ == "__main__":
    main()
    # kit di riconoscimento (colore, sfondo, icone, loghi): copia per gpt in comuni/applica_kit.py
    sys.path.insert(0, os.path.join(HERE, "comuni"))
    import applica_kit
    applica_kit.applica(OUT, "gpt")
