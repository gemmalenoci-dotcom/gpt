# Dati del sito gpt.unlikeacademy.it (20/10/2026): frasi di base, comandi, ricette.
# Le descrizioni sono nostre: le liste di altri (lead magnet altrui) servono solo da ispirazione, non si ricopiano.
# Regole: niente trattini lunghi, niente punto a fine frase, niente marchi nei comandi dei trend.

# ------------------------------------------------------------------ frasi di base (il segnaposto [COMANDO] si riempie con il clic sul chip)
# nome, etichetta del pulsante, a cosa serve, testo
BASI = {
    "uno": dict(
        nome="Uno scatto",
        quando="Per un ritratto, una copertina, un effetto: una foto in, una foto fuori",
        testo=(
            "Usa la foto allegata come riferimento\n"
            "Mantieni il mio viso, i miei tratti e le mie proporzioni: devo restare riconoscibile\n"
            "Applica l'effetto [COMANDO]\n"
            "Risultato realistico e naturale, formato verticale 4:5"
        ),
    ),
    "serie": dict(
        nome="Una serie",
        quando="Per cinque immagini della stessa persona che stanno bene insieme nel feed",
        testo=(
            "Usa la foto allegata come riferimento\n"
            "Mantieni il mio aspetto e uno stile visivo coerente\n"
            "[COMANDO] Crea 5 immagini con la stessa persona, cambiando angolazione, posa e inquadratura"
        ),
    ),
    "prodotto": dict(
        nome="Un prodotto",
        quando="Per un oggetto, un libro, una confezione: senza persona e senza cambiare nulla del prodotto",
        testo=(
            "Usa la foto allegata come riferimento del prodotto\n"
            "Non cambiare forma, colori, etichette né scritte\n"
            "Applica l'effetto [COMANDO]"
        ),
    ),
    "tema": dict(
        nome="Un tema",
        quando="Per schemi e infografiche, quando non parti da una foto ma da un'idea",
        nota="Prima di incollare, scrivi il tuo tema al posto di [IL TUO TEMA]",
        testo=(
            "Crea un'immagine verticale 4:5 sul tema: [IL TUO TEMA]\n"
            "Applica l'effetto [COMANDO]\n"
            "Testi brevi, in italiano, ben leggibili"
        ),
    ),
}

NON_SOMIGLIA = (
    "Mi riconosco poco: riparti dalla foto originale, cambia meno cose e applica un comando alla volta"
)

# ------------------------------------------------------------------ sezioni di comandi
# id, titolo, base di partenza, foto di partenza per le prove (tu | prodotto | None), comandi (nome, descrizione)
SEZIONI = {
    "profilo": dict(
        base="uno", partenza="tu",
        comandi=[
            ("/headshot", "ritratto pulito da studio, per profilo e sito"),
            ("/editorialportrait", "ritratto da rivista, più carattere e più stile"),
            ("/personalbrand", "una foto coerente con il tuo posizionamento"),
            ("/expertlook", "l'aria di chi conosce bene la materia"),
            ("/bossvibe", "postura sicura, da chi guida il progetto"),
            ("/goldenhour", "luce calda di fine giornata"),
            ("/windowlight", "luce naturale da finestra, morbida e vera"),
            ("/softportrait", "ritratto morbido, luce piena, tratti rilassati"),
            ("/candidshot", "sembra uno scatto spontaneo, non in posa"),
            ("/lookbook", "scatto da catalogo moda, con l'outfit in evidenza"),
            ("/workspace", "tu alla scrivania, in un ambiente di lavoro curato"),
            ("/behindthescenes", "te mentre lavori, un momento dietro le quinte"),
        ],
    ),
    "copertine": dict(
        base="uno", partenza="tu",
        comandi=[
            ("/reelcover", "copertina per il Reel: soggetto forte e spazio per il titolo"),
            ("/thumbnail", "anteprima che si legge anche quando è piccola"),
            ("/photoseries", "una serie di foto coerenti invece di una"),
            ("/storyframe", "una foto che sembra un fotogramma di storia"),
            ("/beforeafter", "confronto prima e dopo, affiancato"),
            ("/magazinecover", "copertina di rivista, con testata e titoli"),
            ("/movieposter", "locandina da film, con slogan"),
            ("/moodboard", "ritagli, colori e campioni su una griglia"),
            ("/bookcover", "copertina di libro, per la tua guida o il tuo lead magnet"),
            ("/doubleexposure", "la tua sagoma riempita da un paesaggio"),
            ("/scrapbook", "collage con nastro adesivo e foto stampate"),
            ("/stickersheet", "foglio di adesivi con il bordo bianco"),
        ],
    ),
    "prodotto": dict(
        base="prodotto", partenza="prodotto",
        comandi=[
            ("/productshot", "prodotto pulito su fondo da studio"),
            ("/flatlay", "composizione vista dall'alto"),
            ("/knolling", "oggetti allineati ad angolo retto"),
            ("/packaging", "confezione, etichetta, sacchetto"),
            ("/showcase", "prodotto protagonista, con un faro puntato"),
            ("/macro", "primissimo piano sulla texture"),
            ("/inhand", "il prodotto in mano, a scala reale"),
            ("/uimockup", "la tua app o il tuo sito dentro un telefono"),
            ("/adcreative", "annuncio pronto, con prodotto e testo"),
            ("/3dbillboard", "prodotto su un cartellone 3D gigante"),
            ("/productexplosion", "prodotto che si apre in ingredienti e pezzi"),
            ("/logogrid", "il tuo logo sulla sua griglia di costruzione"),
        ],
    ),
    "trend": dict(
        base="uno", partenza="tu",
        comandi=[
            ("/actionfigure", "tu come personaggio da collezione, in scatola"),
            ("/plushie", "tu come peluche"),
            ("/keychain", "tu come portachiavi"),
            ("/crochet", "tu all'uncinetto"),
            ("/minime", "una versione in miniatura di te dentro una scena vera"),
            ("/polaroid", "istantanea d'epoca con il bordo bianco"),
            ("/yearbook", "ritratto da annuario anni 90 o 2000"),
            ("/emoji", "tu come emoji o sticker 3D"),
            ("/caricature", "esagerata ma riconoscibile"),
            ("/latteart", "il tuo viso o il tuo logo nella schiuma del caffè"),
            ("/statue", "tu in versione scultura di marmo"),
            ("/claymation", "tu in plastilina, stile animazione a passo uno"),
            ("/70s", "tu negli anni 70, con colori, look e atmosfera dell'epoca"),
            ("/impressionism", "la tua foto come un quadro dipinto a pennellate"),
            ("/enamelpin", "tu come spilla smaltata, da attaccare allo zaino"),
        ],
    ),
    "schemi": dict(
        base="tema", partenza=None,
        comandi=[
            ("/infographic", "dati, icone e gerarchia"),
            ("/blueprint", "linee bianche su blu, piano tecnico"),
            ("/schematic", "diagramma con didascalie"),
            ("/explodedview", "oggetto smontato, con i pezzi in ordine"),
            ("/xray", "radiografia degli interni"),
            ("/cutaway", "oggetto tagliato a metà"),
            ("/anatomy", "l'oggetto con i dettagli ingranditi e le didascalie"),
            ("/isometric", "vista a 45 gradi, pulita"),
            ("/whiteboard", "lavagna con frecce, aria di sessione di lavoro"),
            ("/napkinsketch", "schizzo col pennarello su un tovagliolo"),
            ("/handwritten", "appunto a mano su carta vera"),
            ("/timeline", "tappe su un asse"),
            ("/annotated", "foto vera con note a mano sopra"),
        ],
    ),
    "luce": dict(
        base="uno", partenza="tu",
        comandi=[
            ("/cinematic", "look da film"),
            ("/dramaticlight", "luce intensa e teatrale"),
            ("/moody", "atmosfera scura ed emotiva"),
            ("/noir", "scuro, misterioso, in bianco e nero"),
            ("/neonlight", "luce colorata al neon"),
            ("/35mm", "grana da pellicola"),
            ("/blackandwhite", "bianco e nero, contrasto pulito"),
            ("/softlight", "luce morbida, senza ombre dure"),
            ("/closeup", "primo piano"),
            ("/wideshot", "inquadratura larga, con l'ambiente intorno"),
            ("/heroangle", "angolazione dal basso, forte"),
            ("/pov", "la scena vista in prima persona, dai tuoi occhi"),
            ("/foregroundframe", "un elemento sfocato in primo piano che incornicia la scena"),
            ("/longexposure", "il movimento diventa scia di luce"),
            ("/underwater", "tu sott'acqua, con la luce che filtra dalla superficie"),
        ],
    ),
    "parole": dict(
        base="uno", partenza="tu",
        comandi=[
            ("low angle", "angolo · dal basso"),
            ("high angle", "angolo · dall'alto"),
            ("bird's-eye view", "angolo · a volo d'uccello"),
            ("close-up", "inquadratura · primo piano"),
            ("medium shot", "inquadratura · dalla vita in su"),
            ("wide shot", "inquadratura · campo largo"),
            ("35mm lens", "lente · sguardo ampio, da reportage"),
            ("85mm lens", "lente · ritratto, sfondo morbido"),
            ("shallow depth of field", "lente · sfondo sfocato"),
            ("golden hour", "luce · tramonto, calda"),
            ("backlit", "luce · controluce"),
            ("soft light", "luce · morbida e diffusa"),
        ],
    ),
}

# ------------------------------------------------------------------ ricette (più comandi nella stessa frase)
RICETTE = {
    "feed": dict(titolo="Set per il feed", base="serie", sez="profilo",
                 testo="Cinque foto coerenti, con luce calda, per riempire il profilo",
                 comandi=["/personalbrand", "/goldenhour", "/photoseries"]),
    "reel": dict(titolo="Copertina Reel", base="uno", sez="copertine",
                 testo="Un primo piano con luce forte, con il soggetto in primo piano e il titolo da aggiungere dopo",
                 comandi=["/reelcover", "/closeup", "/dramaticlight"]),
    "carosello": dict(titolo="Carosello che spiega", base="tema", sez="schemi",
                      testo="Un tema spiegato con uno schema, per una slide o per la copertina del carosello",
                      comandi=["/infographic", "/whiteboard"]),
    "prodotto": dict(titolo="Prodotto su fondo pulito", base="prodotto", sez="prodotto",
                     testo="Il prodotto protagonista, luce morbida, niente distrazioni intorno",
                     comandi=["/productshot", "/softlight"]),
}

# ------------------------------------------------------------------ pagine
# file, titolo, sezioni dentro la pagina
PAGINE = [
    ("index.html", "Home"),
    ("foto-profilo.html", "Foto profilo"),
    ("copertine.html", "Copertine"),
    ("prodotto.html", "Prodotto"),
    ("trend-schemi-luce.html", "Trend, schemi, luce"),
]


def conta():
    return sum(len(s["comandi"]) for k, s in SEZIONI.items() if k != "parole")
