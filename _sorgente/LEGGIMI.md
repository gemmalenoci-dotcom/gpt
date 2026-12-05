# Sorgente del sito gpt.unlikeacademy.it

Le cinque pagine del sito («Una foto, una frase, un comando») non si scrivono a mano: nascono da qui
Un solo comando le ricostruisce uguali a quelle online, con tutto quello che prima si aggiungeva dopo (striscia della live, cancello mail di TikTok e Instagram, kit grafico)

```bash
python3 _sorgente/aggiungi.py /70s "descrizione" trend --pr   # aggiunge un comando: dati.py, prova, build, controlli, pull request
python3 _sorgente/tutto.py              # costruisce le pagine e fa tutti i controlli
python3 _sorgente/tutto.py --confronta  # non tocca niente: dice se le pagine del sito sono quelle che il sorgente produce
```

Nel repo la cartella si chiama `_sorgente/` e il sito è la cartella madre (index.html e le altre pagine)
Su Drive di Gemma la stessa cartella si chiama `_sorgente-gpt/` e il sito sta in `../gpt/`: `percorsi.py` lo capisce da solo
GitHub Pages non pubblica le cartelle che iniziano con `_`: questa cartella non compare sul sito

## Cosa c'è dentro
| File | A cosa serve |
|---|---|
| `aggiungi.py` | **aggiunge un comando con un solo comando**: lo scrive in `dati.py`, porta la prova, ricostruisce, controlla e con `--pr` apre la pull request |
| `dati.py` | frasi di base, comandi con la descrizione, ricette (lo modifica `aggiungi.py`, o a mano) |
| `build.py` | testi e struttura delle cinque pagine, robots, sitemap: lancia anche `passi.py` e il kit |
| `passi.py` | striscia della live, cancello mail TikTok e Instagram, pagina `/tiktok`, copia dei due JavaScript |
| `comuni/` | kit grafico del sito gpt (colore, righe, logo di ChatGPT, tre icone) e i due JavaScript del cancello |
| `prove.py` · `importa-prove.py` | manifesto `prove/prove.json` · porta le foto di prova in `prove/` (jpg, 720 px) con i nomi giusti |
| `testi.py` | regole di scrittura: niente trattini lunghi, cuori, emoji, punti a fine frase |
| `controlla.py` · `prova-chip.py` | controllo a 5 larghezze · clic dei chip, frasi, ricette, prove, console (servono Playwright e Chrome) |
| `tutto.py` · `servi.py` | il comando unico · il server locale che usano i controlli (porta 8861 se lo lanci a mano) |
| `percorsi.py` | dove sta il sito (repo o Drive) |
| `og.py` · `og.html` · `testo-telefono.py` | anteprima del link · testo con tutti i comandi da tenere sul telefono |

Non si modificano a mano: le cinque pagine `.html`, `robots.txt`, `sitemap.xml`, `prove/prove.json`, `tiktok/index.html`, `assets/accesso-*.js` (la build li riscrive)
Si modificano a mano, e restano come sono: `assets/stile.css`, `assets/gpt.css`, `assets/pagina.js`, font, texture, `prove/*.jpg`

## Aggiungere un comando
La via rapida: `python3 _sorgente/aggiungi.py /70s "descrizione senza punto finale" trend --pr`, con la prova `--prova risultato.png --partenza-ok` (nata dalla foto di partenza del sito) oppure `--prova risultato.png --prima foto.png` (nata da un'altra foto, serve il permesso di chi è ritratto). Sezioni: profilo, copertine, prodotto, trend, schemi, luce, parole
A mano, gli stessi passaggi:
1. In `dati.py`, nella sezione giusta, una riga `("/nome", "descrizione senza punto finale")`
2. Se hai la prova: la foto del risultato, nata dalla foto di partenza del sito, si chiama `<nome senza barra>-dopo.png` (per `/70s` diventa `70s-dopo.png`), poi `python3 _sorgente/importa-prove.py <cartella con le foto>`
3. `python3 _sorgente/tutto.py`
4. `git status`: devono cambiare solo la pagina della sezione, `index.html` (il conteggio), `prove/prove.json` e le immagini nuove

La foto di partenza vale per tutte le prove di una sezione: `prove/partenza-tu.jpg` per profilo, copertine, trend, luce e parole, `prove/partenza-prodotto.jpg` per prodotto, nessuna per gli schemi
Una prova nata da un'altra foto mostrerebbe il «Prima» di una persona accanto al «Dopo» di un'altra: si pubblica solo con la coppia `<comando>-prima` e `<comando>-dopo` della stessa foto, con il permesso di chi è ritratto

## Cosa si può mettere in questo repo, e cosa no
Il repo è **pubblico**: chiunque legge anche la cronologia dei commit
- Sì: codice di build, testi, frasi e comandi (sono già sulle pagine), id dei moduli MailerLite che compaiono già nel codice della pagina, loghi dei marchi usati come indicazione dello strumento, foto di prova fatte dalla foto di partenza del sito
- No, mai: chiavi, token, password, file `.env`, indirizzi email o telefoni di persone, liste di iscritti o clienti, esportazioni di MailerLite, Close, ManyChat, Circle o Stratego, id interni di automazioni e flussi, prezzi interni, contratti
- No: foto di persone che non hanno dato il permesso, originali ad alta risoluzione delle prove, schermate di chat o di strumenti con nomi di clienti, cartella `shots/` dei controlli
- Se per sbaglio finisce un segreto in un commit, non basta cancellarlo nel commit dopo: scrivi subito a Gemma, la chiave va cambiata
