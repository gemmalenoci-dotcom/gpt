#!/usr/bin/env python3
"""Kit di riconoscimento delle risorse (19/10/2026): colore, sfondo, timbro con la parola, icone e loghi veri.
Uso:  python3 applica_kit.py <cartella-del-sito> <nome>     con nome = cervello | claude | montaggio | motion | ganci | smm | gpt | template
È idempotente (segna le pagine con il commento <!-- kit -->). Il CSS si aggiunge a assets/stile.css o cervello.css,
oppure dentro la pagina se il sito non ha un file di stile. I loghi stanno in _scripts-comuni/loghi (marchi dei
rispettivi proprietari: la nota in fondo alla pagina lo dice). Le icone sono di Lucide (licenza ISC).
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LOGHI = os.path.join(HERE, "loghi")
# copia per il sito gpt (sorgente autonomo): le icone stanno accanto, in comuni/icone
# (l'originale condiviso, _scripts-comuni/applica_kit.py, le cerca in _anteprima-icone/icone)
LUCIDE = os.path.join(HERE, "icone")
MARK = "Kit di riconoscimento della risorsa (19/10/2026)"

PATTERN = {
    "rigato": "repeating-linear-gradient(transparent,transparent 31px,rgba(59,54,56,.09) 31px,rgba(59,54,56,.09) 32px)",
    "puntinato": "radial-gradient(rgba(91,56,196,.22) 1.6px,transparent 1.7px) 0 0/22px 22px",
    "diagonale": "repeating-linear-gradient(135deg,rgba(43,75,209,.08) 0 2px,transparent 2px 18px)",
    "verticale": "repeating-linear-gradient(90deg,rgba(10,125,90,.10) 0 1.5px,transparent 1.5px 24px)",
    "bande": "repeating-linear-gradient(0deg,rgba(200,50,31,.07) 0 14px,transparent 14px 28px)",
}


def icona(nome, cls="ic"):
    s = open(os.path.join(LUCIDE, nome + ".svg"), encoding="utf-8").read()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", s, flags=re.S).group(1)
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>'


X = '<svg class="x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M3 3L21 21M21 3L3 21"/></svg>'


def tile_logo(file, alt, grande=False, barrato=False, src_dir="assets/loghi", scuro=False):
    cl = "kt" + (" grande" if grande else "") + (" barrato" if barrato else "") + (" scuro" if scuro else "")
    return f'<span class="{cl}"><img src="{src_dir}/{file}" alt="{alt}" width="30" height="30">{X if barrato else ""}</span>'


def tile_icona(nome, grande=False, barrato=False):
    cl = "kt" + (" grande" if grande else "") + (" barrato" if barrato else "")
    return f'<span class="{cl}">{icona(nome)}{X if barrato else ""}</span>'


def kit(contenuto):
    return f'<!-- kit --><div class="kit">{contenuto}</div>'


def cap(t):
    return f'<span class="cap">{t}</span>'


SITI = {
    "cervello": dict(
        parola="CERVELLO", acc=None, hero=None, logos=["claude.svg", "chatgpt.svg", "gemini.svg"],
        kit=lambda: kit(tile_icona("brain", grande=True) + tile_logo("claude.svg", "Claude", barrato=True) + tile_logo("chatgpt.svg", "ChatGPT", barrato=True)
                        + tile_logo("gemini.svg", "Gemini", barrato=True) + tile_icona("bot", barrato=True) + cap("prima la testa, poi gli strumenti")),
        marchi="Claude, ChatGPT e Gemini sono marchi dei rispettivi proprietari, mostrati solo per indicare gli strumenti: nessuna approvazione o partnership",
    ),
    "claude": dict(
        parola="CLAUDE", acc="#B8570A", hero=("rigato", "#FDF0E2", "#FBE9D6"), logos=["claude.svg"],
        kit=lambda: kit(tile_logo("claude.svg", "Claude", grande=True) + tile_icona("message-square") + tile_icona("sparkles") + tile_icona("pen-line")),
        marchi="Claude è un marchio di Anthropic, mostrato solo per indicare lo strumento: nessuna approvazione o partnership",
        extra=[("<span>claude.ai</span>", '<span><img class="logo-in" src="assets/loghi/claude.svg" alt="" width="20" height="20">claude.ai</span>')],
    ),
    "montaggio": dict(
        parola="MONTAGGIO", acc="#5B38C4", hero=("puntinato", "#F0ECFA", "#EDE7FA"), logos=["claude.svg", "chatgpt.svg", "adobe.svg", "remotion.png"],
        kit=lambda: kit(tile_icona("clapperboard", grande=True) + tile_logo("claude.svg", "Claude") + tile_logo("chatgpt.svg", "ChatGPT") + tile_logo("adobe.svg", "Adobe")
                        + tile_logo("remotion.png", "Remotion") + cap("funziona con")),
        marchi="Claude, ChatGPT, Adobe e Remotion sono marchi dei rispettivi proprietari, mostrati solo per indicare gli strumenti: nessuna approvazione o partnership",
        extra=[('<span class="chi">Strada 1 · con Adobe</span>', '<span class="chi"><img class="logo-in" src="assets/loghi/adobe.svg" alt="" width="20" height="20">Strada 1 · con Adobe</span>'),
               ('<span class="chi">Strada 2 · con Remotion</span>', '<span class="chi"><img class="logo-in" src="assets/loghi/remotion.png" alt="" width="20" height="20">Strada 2 · con Remotion</span>')],
    ),
    "motion": dict(
        parola="MOTION", acc="#2B4BD1", hero=("diagonale", "#ECEFFC", "#E6EAFB"), logos=["claude.svg"],
        kit=lambda: kit(tile_icona("type", grande=True) + tile_logo("claude.svg", "Claude") + tile_logo("higgsfield-logo.svg", "Higgsfield", src_dir="assets/img", scuro=True) + cap("Claude + Katana di Higgsfield")),
        marchi="Claude e Higgsfield sono marchi dei rispettivi proprietari, mostrati solo per indicare gli strumenti: nessuna approvazione o partnership. Il link di Higgsfield è affiliato, come indicato nella pagina",
    ),
    "gpt": dict(
        parola="GPT", acc="#0A7D5A", hero=("verticale", "#E8F5EF", "#DDF0E6"), logos=["chatgpt.svg"],
        kit=lambda: kit(tile_logo("chatgpt.svg", "ChatGPT", grande=True) + tile_icona("aperture") + tile_icona("wand-sparkles") + tile_icona("sparkles") + cap("foto + frase + comando")),
        marchi="ChatGPT è un marchio di OpenAI, mostrato solo per indicare lo strumento: nessuna approvazione o partnership",
        extra=[("<span>chatgpt.com</span>", '<span><img class="logo-in" src="assets/loghi/chatgpt.svg" alt="" width="20" height="20">chatgpt.com</span>')],
    ),
    "template": dict(
        parola="TEMPLATE", acc="#C8321F", hero=("bande", "#FDEEEA", "#FBE4DE"), logos=["canva.svg"],
        kit=lambda: kit(tile_logo("canva.svg", "Canva", grande=True) + tile_icona("copy") + tile_icona("pen-line") + tile_icona("layout-template") + cap("apri · fai una copia · cambia")),
        marchi="Canva è un marchio di Canva, mostrato solo per indicare lo strumento: nessuna approvazione o partnership",
    ),
    "ganci": dict(
        parola="GANCIO", acc="swap-ganci", hero=None, logos=[],
        kit=lambda: kit(tile_icona("crosshair", grande=True) + tile_icona("megaphone") + '<span class="voto87"><b>87</b>/100</span>'),
        marchi=None,
    ),
    "smm": dict(
        parola="SMM", acc=None, hero=None, logos=[],
        kit=lambda: kit(tile_icona("calendar-days", grande=True) + tile_icona("notebook-pen") + tile_icona("layers")),
        marchi=None,
    ),
}

BASE_CSS = """
.rigatop{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.timbro{font-family:'Gochi Hand',cursive;font-size:1.3rem;line-height:1;color:var(--fucsia);rotate:-4deg;border:2.5px solid var(--fucsia);border-radius:10px;padding:4px 12px 2px;white-space:nowrap;display:inline-block}
.kit{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:22px}
.kit .cap{font-family:'Gochi Hand',cursive;font-size:1.2rem;line-height:1.1;color:var(--fucsia);rotate:-2deg;margin-left:6px}
.kt{position:relative;width:54px;height:54px;border-radius:15px;background:#fff;border:2px solid var(--fucsia);box-shadow:3px 4px 0 var(--fucsia);display:flex;align-items:center;justify-content:center;color:var(--fucsia);flex:none}
.kt.grande{width:68px;height:68px;border-radius:18px}
.kt img{width:30px;height:30px;object-fit:contain;display:block}
.kt.grande img{width:38px;height:38px}
.kt svg.ic{width:28px;height:28px}
.kt.grande svg.ic{width:36px;height:36px}
.kt.scuro{background:#2B2628;border-color:#2B2628}
.kt.barrato{box-shadow:none;border-color:var(--line,#E4E0D9)}
.kt.barrato img,.kt.barrato svg.ic{filter:grayscale(1);opacity:.45}
.kt svg.x{position:absolute;left:6px;top:6px;width:calc(100% - 12px);height:calc(100% - 12px);color:var(--fucsia)}
.voto87{display:inline-flex;align-items:baseline;gap:2px;border:3px solid var(--fucsia);border-radius:100px;padding:6px 18px;background:#fff;color:var(--fucsia);font-weight:700}
.voto87 b{font-size:2rem;letter-spacing:-.05em;font-weight:900;color:var(--fucsia)}
.logo-in{width:20px;height:20px;vertical-align:-4px;margin-right:6px;object-fit:contain;display:inline-block}
.marchi{font-size:12.5px;color:var(--gray,#665E61);max-width:46em;margin:10px auto 0;line-height:1.45}
@media(max-width:640px){.kt{width:48px;height:48px}.kt.grande{width:60px;height:60px}.kit{gap:8px}}
"""


def css_sito(nome, cfg, dentro_pagina):
    out = f"\n/* {MARK} */\n"
    if cfg["acc"] == "swap-ganci":
        out += ":root{--pink:#227CC0;--pink-dark:#1B669F;--pink-soft:#E3EEF7;--blue:#CD2471;--blue-soft:#F7E3ED;--fucsia:#227CC0}\n"
    elif cfg["acc"]:
        out += f":root{{--fucsia:{cfg['acc']}}}\n"
    else:
        out += ":root{--fucsia:#CD2471}\n" if nome in ("smm",) else ""
    if cfg["hero"]:
        pat, t1, t2 = cfg["hero"]
        tex = "assets/texture/grana-leggera.jpg" if dentro_pagina else "texture/grana-leggera.jpg"
        out += (f".hero{{background:url({tex}) center/cover,{PATTERN[pat]},linear-gradient(165deg,{t1} 0%,#F8F7F3 58%,{t2} 100%);"
                "background-blend-mode:multiply,normal,normal}\n")
    return out + BASE_CSS


def inietta_html(t, nome, cfg, home):
    if "<!-- kit -->" in t and home:
        return t
    parola = cfg["parola"]
    if home:
        # timbro accanto all'etichetta dell'apertura (20/10: non per cervello, claude e montaggio, che dicono solo «Gratis»)
        if nome in ("cervello", "claude", "montaggio", "gpt", "template"):
            pass
        elif nome == "smm":
            t = re.sub(r'(<span class="kicker"><span class="dot"></span>Gratis per le social media manager</span>)',
                       r'<div class="rigatop">\1<span class="timbro">' + parola + '</span></div>', t, count=1)
        else:
            t = re.sub(r'(<span class="(?:eyebrow|kicker)">(?:(?!</span>).)*</span>)',
                       lambda m: f'<div class="rigatop">{m.group(1)}<span class="timbro">{parola}</span></div>', t, count=1, flags=re.S)
        k = cfg["kit"]()
        if nome == "motion":
            t = t.replace('<a class="hfcard"', k + '<a class="hfcard"', 1)
        elif nome == "ganci":
            t = re.sub(r'(<p class="lede">.*?</p>)', lambda m: m.group(1) + k, t, count=1, flags=re.S)
        elif nome == "smm":
            t = t.replace('<div class="herometa">', k + '<div class="herometa">', 1)
        else:
            t = t.replace('<div class="btns">', k + '<div class="btns">', 1)
        for vecchio, nuovo in cfg.get("extra", []):
            t = t.replace(vecchio, nuovo, 1)
    # nota sui marchi in fondo (tutte le pagine del sito)
    if cfg.get("marchi") and 'class="marchi"' not in t:
        nota = f'<p class="marchi">{cfg["marchi"]}</p>'
        if "<p>© 2026 Unlike</p>" in t:
            t = t.replace("<p>© 2026 Unlike</p>", nota + "<p>© 2026 Unlike</p>", 1)
        elif "</footer>" in t:
            t = t.replace("</footer>", nota + "</footer>", 1)
    return t


def applica(cartella, nome):
    cfg = SITI[nome]
    cartella = os.path.abspath(cartella)
    # loghi
    if cfg["logos"]:
        os.makedirs(os.path.join(cartella, "assets", "loghi"), exist_ok=True)
        for f in cfg["logos"]:
            shutil.copy(os.path.join(LOGHI, f), os.path.join(cartella, "assets", "loghi", f))
    css_file = next((p for p in (os.path.join(cartella, "assets", "cervello.css"), os.path.join(cartella, "assets", "stile.css")) if os.path.exists(p)), None)
    css_file_ok = css_file if (nome != "cervello" or (css_file and css_file.endswith("cervello.css"))) else None
    fatti = []
    for f in sorted(os.listdir(cartella)):
        if not f.endswith(".html") or f.startswith("_"):
            continue
        p = os.path.join(cartella, f)
        t = open(p, encoding="utf-8").read()
        home = f == "index.html"
        n = inietta_html(t, nome, cfg, home)
        # CSS dentro la pagina quando il sito non ha un file di stile collegato (ganci, smm, home di aigratis)
        collegata = re.search(r'href="assets/(stile|cervello)\.css', n) is not None
        if not collegata and MARK not in n and "</style>" in n and (home or nome in ("ganci", "smm")):
            i = n.find("</style>")
            n = n[:i] + css_sito(nome, cfg, True) + n[i:]
        if n != t:
            open(p, "w", encoding="utf-8").write(n)
            fatti.append(f)
    css_scritto = False
    if css_file_ok:
        c = open(css_file_ok, encoding="utf-8").read()
        if MARK not in c:
            open(css_file_ok, "w", encoding="utf-8").write(c.rstrip("\n") + "\n" + css_sito(nome, cfg, False))
            css_scritto = True
    print(f"{nome}: {len(fatti)} pagine modificate ({', '.join(fatti) or '-'}) · css file: {'aggiunto' if css_scritto else 'già presente o non serve'}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[2] not in SITI:
        sys.exit("uso: applica_kit.py <cartella> <" + "|".join(SITI) + ">")
    applica(sys.argv[1], sys.argv[2])
