# Rifà l'anteprima del link (assets/img/og-gpt.jpg): serve il sito in locale su 8861 con og.html copiato come _og.html
import sys
import os
PORTA = os.environ.get('PORTA', '8861')  # porta del server locale
from playwright.sync_api import sync_playwright
out = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(f"http://localhost:{PORTA}/_og.html"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(500)
    pg.screenshot(path=out, type="jpeg", quality=86); b.close()
print("og ok")
