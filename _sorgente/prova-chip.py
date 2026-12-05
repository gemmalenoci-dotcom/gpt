# Prova funzionale: i chip copiano la frase intera (base + comando), la frase di base si cambia, le ricette copiano più comandi,
# le prove prima e dopo compaiono se ci sono i file, nessun errore in console. Serve il sito in locale su 8861 (python3 servi.py, o tutto.py).
# Uso: ~/Unlike-motori/venv/bin/python prova-chip.py
import os
PORTA = os.environ.get('PORTA', '8861')  # porta del server locale
from playwright.sync_api import sync_playwright
ok = True
def verifica(nome, cond, extra=""):
    global ok
    print(("OK   " if cond else "KO   ") + nome + (" " + str(extra) if extra and not cond else ""))
    ok = ok and cond
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": 1280, "height": 900}, permissions=["clipboard-read", "clipboard-write"])
    pg = ctx.new_page()
    err = []
    pg.on("console", lambda m: err.append((m.type, m.text)) if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: err.append(("pageerror", str(e))))
    # una richiesta interrotta perché si cambia pagina (ERR_ABORTED) non è un guasto del sito: i file mancanti li prende il controllo sul codice 404
    pg.on("requestfailed", lambda r: err.append(("requestfailed", r.url + " " + str(r.failure))) if "ERR_ABORTED" not in str(r.failure) else None)
    pg.on("response", lambda r: err.append(("http" + str(r.status), r.url)) if r.status >= 400 else None)
    clip = lambda: pg.evaluate("navigator.clipboard.readText()")

    pg.goto(f"http://localhost:{PORTA}/foto-profilo.html"); pg.wait_for_load_state("networkidle")
    box = pg.locator("#box-profilo")
    box.locator(".chip[data-c='/headshot']").click()
    t = clip()
    verifica("chip copia la frase intera (uno scatto)", "Applica l'effetto /headshot" in t and t.startswith("Usa la foto allegata come riferimento") and "[COMANDO]" not in t, t)
    verifica("anteprima aggiornata", "/headshot" in box.locator(".pv").inner_text())
    box.locator(".chip[data-c='/goldenhour']").click()
    verifica("secondo chip, anteprima segue", "/goldenhour" in clip() and "/goldenhour" in box.locator(".pv").inner_text())
    pg.wait_for_timeout(300)
    verifica("chip mostra Copiato", "copiato" in box.locator(".chip[data-c='/goldenhour'] .cp").inner_text().lower())
    box.locator(".bases button[data-base='serie']").click()
    box.locator(".chip[data-c='/lookbook']").click()
    t = clip()
    verifica("cambio frase di base (serie)", t.startswith("Usa la foto allegata come riferimento\nMantieni il mio aspetto") and "/lookbook Crea 5 immagini" in t, t)
    box.locator(".bases button[data-base='tema']").click()
    verifica("nota «tuo tema» visibile", box.locator(".agg").is_visible())
    box.locator(".cp-prev").click()
    verifica("Copia la frase (anteprima) copia lo stesso", "[IL TUO TEMA]" in clip() and "/lookbook" in clip())
    # ricetta
    pg.locator("#profilo .cp-ric").click()
    t = clip()
    verifica("ricetta copia tre comandi in una frase", "/personalbrand /goldenhour /photoseries Crea 5 immagini" in t and "[COMANDO]" not in t, t)
    # frase intera
    pg.locator("#profilo .copy[data-target='b-nonsomiglia']").click()
    verifica("«Se non ti somiglia» copiata", clip().startswith("Mi riconosco poco"))

    pg.goto(f"http://localhost:{PORTA}/trend-schemi-luce.html"); pg.wait_for_load_state("networkidle")
    sc = pg.locator("#box-schemi")
    verifica("schemi parte dalla frase «Un tema»", sc.locator(".bases button[aria-pressed=true]").inner_text() == "Un tema")
    sc.locator(".chip[data-c='/blueprint']").click()
    verifica("schemi copia la frase tema", clip().startswith("Crea un'immagine verticale 4:5 sul tema: [IL TUO TEMA]\nApplica l'effetto /blueprint"), clip())
    pg.locator("#box-parole .chip[data-c=\"bird's-eye view\"]").click()
    verifica("parole senza barra con apostrofo", "Applica l'effetto bird's-eye view" in clip(), clip())

    pg.goto(f"http://localhost:{PORTA}/prodotto.html"); pg.wait_for_load_state("networkidle")
    pr = pg.locator("#box-prodotto")
    verifica("prodotto parte da «Un prodotto»", pr.locator(".bases button[aria-pressed=true]").inner_text() == "Un prodotto")
    pr.locator(".chip[data-c='/flatlay']").click()
    verifica("prodotto copia la frase prodotto", clip().startswith("Usa la foto allegata come riferimento del prodotto") and "/flatlay" in clip())

    # prove: se nella copia di prova ci sono file, compaiono
    pg.goto(f"http://localhost:{PORTA}/foto-profilo.html"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(500)
    n = pg.locator("#box-profilo .pd").count()
    print(f"INFO prove visibili nella pagina profilo: {n}")
    vis = pg.locator("#box-profilo .pdbox").is_visible()
    verifica("sezione «Prima e dopo» visibile solo se ci sono prove", vis == (n > 0))

    gravi = [e for e in err if e[0] in ("error", "pageerror", "requestfailed") or e[0].startswith("http")]
    verifica("nessun errore in console", not gravi, gravi)
    b.close()
raise SystemExit(0 if ok else 1)
