# Controlla le regole di scrittura sul testo visibile delle pagine: niente trattini lunghi, cuori, emoji,
# niente punto a fine frase (si va a capo o si usa una virgola), niente "assistente AI"
import re, html, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from percorsi import SITO as cart  # noqa: E402
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️⬀-⯿]")  # le frecce ← → ↓ dei pulsanti non sono emoji
CUORI = re.compile("[♡♥❤❣]")
tot = 0
for f in sorted(glob.glob(cart + "/*.html")):
    t = open(f, encoding="utf-8").read()
    t = re.sub(r"<(style|script).*?</\1>", "", t, flags=re.S)
    t = re.sub(r"<pre[^>]*>(.*?)</pre>", lambda m: "\n§PRE§" + m.group(1) + "§/PRE§\n", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "\n", t)
    t = html.unescape(t)
    prob = []
    for riga in t.split("\n"):
        r = riga.strip()
        if not r:
            continue
        if "—" in r or "–" in r:
            prob.append("TRATTINO LUNGO: " + r[:80])
        if CUORI.search(r):
            prob.append("CUORE: " + r[:80])
        if EMOJI.search(r):
            prob.append("EMOJI/FRECCIA: " + r[:80])
        if re.search(r"assistente\s+(ai|ia)\b", r, re.I):
            prob.append("ASSISTENTE AI: " + r[:80])
        if re.search(r"(?<![.\d])\.(?=\s+[A-ZÀÈÉÌÒÙ«\"(])", r):
            prob.append("PUNTO IN MEZZO: " + r[:100])
        if r.endswith(".") and not r.endswith("..."):
            prob.append("PUNTO FINALE: " + r[-80:])
    print(os.path.basename(f), "OK" if not prob else "")
    for p in dict.fromkeys(prob):
        print("   ", p)
    tot += len(prob)
sys.exit(1 if tot else 0)
