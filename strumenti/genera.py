#!/usr/bin/env python3
"""Genera le pagine del sito (italiano e inglese) da un solo posto.

    python3 strumenti/genera.py             usa dati/release.json
    python3 strumenti/genera.py --release   prima aggiorna dati/release.json da GitHub

Solo libreria standard. Le pagine generate si caricano nel repo: GitHub Pages le serve cosi' come sono.
"""
import json
import sys
import urllib.error
import urllib.request
from datetime import date
from html import escape
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
SITO = "https://digitarti.github.io"
DATI = RADICE / "dati" / "release.json"
REPO = {
    "Grillo": "digitARTI/Grillo", "Arnia": "digitARTI/Arnia", "turnlink": "digitARTI/turnlink",
    "websearch-mcp": "digitARTI/websearch-mcp", "Touchbridge": "digitARTI/touchbridge",
    "Tassello": "svitaTLCO/tassello",
}
MESI = {
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(),
    "en": "January February March April May June July August September October November December".split(),
}


def aggiorna_release():
    trovate = []
    for nome, repo in REPO.items():
        richiesta = urllib.request.Request(f"https://api.github.com/repos/{repo}/releases/latest",
                                           headers={"Accept": "application/vnd.github+json", "User-Agent": "site-build"})
        try:
            with urllib.request.urlopen(richiesta, timeout=20) as r:
                d = json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:  # nessuna release pubblicata
                continue
            raise
        trovate.append({"nome": nome, "versione": d["tag_name"].lstrip("v"), "data": d["published_at"][:10],
                        "url": d["html_url"]})
    trovate.sort(key=lambda r: r["data"], reverse=True)
    DATI.write_text(json.dumps(trovate, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def data_estesa(iso, lingua):
    d = date.fromisoformat(iso)
    return f"{d.day} {MESI[lingua][d.month - 1]} {d.year}"


T = {
    "it": {
        "home": "/", "grillo": "/grillo/", "altra": "en", "altra_nome": "English", "salta": "Vai al contenuto",
        "titolo": "digitARTI: tool open source e accessibilità",
        "descr": "Tool open source di Sandro, sviluppatore a Modena: accessibilità, strumenti per sviluppatori e utility.",
        "marchio": "digitARTI, pagina iniziale", "nav": "Navigazione",
        "voci": [("/#progetti", "Progetti"), ("/grillo/", "Grillo"), ("/#versioni", "Versioni"), ("/#chi-sono", "Chi sono")],
        "h1": "Tool open source e accessibilità.",
        "intro": "Sono Sandro. Sviluppo uno screen reader per Windows, strumenti per chi programma e utility di tutti i giorni. Il codice è pubblico su GitHub.",
        "prova": "Naviga come chi usa uno screen reader",
        "prova_nota": "Ti sposti un elemento alla volta e leggi quello che sente chi non vede lo schermo.",
        "grillo_sotto": "Lettore di schermo e assistente vocale per Windows, in un'applicazione sola.",
        "grillo_testo": "Il lettore dice dove ti trovi mentre ti sposti con la tastiera e legge finestre, documenti e pagine web. L'assistente apre programmi, cerca file e descrive la schermata quando glielo chiedi a voce.",
        "scopri": "Scopri Grillo", "scarica": "Scarica Grillo", "codice": "Codice su GitHub",
        "vedi": "Vedi {} su GitHub",
        "aree": ("Accessibilità", "Strumenti per sviluppatori", "Utility"),
        "arnia": ("Costruisci un agente AI da un modello pronto o collegando moduli, tutto da tastiera e con lo screen reader. Per Windows e Mac.", "TypeScript, in sviluppo"),
        "turnlink": ("Fa scambiare messaggi ai coding agent (OpenCode, Codex, Claude Code) su più computer, e sveglia le sessioni ferme quando ne arriva uno.", "JavaScript"),
        "websearch": ("Ricerca web per gli assistenti che usano MCP, sul tuo server. Dà risultati ordinati e il testo pulito delle pagine, senza API a pagamento.", "Python, licenza MIT"),
        "altri": [("codecraft-skills", "66 refactoring e 22 design pattern come skill per coding agent."),
                  ("agent-workshop", "Porta un coding agent in un progetto esistente, con controlli di qualità e un limite di token."),
                  ("jev-skill", "Ricerca e skill per coordinare gruppi di modelli locali piccoli.")],
        "touch": ("Un vecchio iPad, un telefono o un qualsiasi browser diventa il telecomando del tuo Mac o PC: mouse, tasti e 50 widget. Funziona nella rete di casa, senza account né cloud.", "Python, licenza MIT"),
        "touch_alt": "Touchbridge su un tablet e due telefoni: la dashboard con batteria, processore, orologio e meteo, il catalogo dei widget e i tasti multimediali.",
        "tass": ("Documenti, calcoli, impaginazione, foto, audio e video. Ogni strumento è un solo file HTML: lo apri nel browser, senza installare niente.", "HTML, licenza EUPL-1.2"),
        "tass_alt": "Tassello mentre impagina un volantino: l'elenco delle pagine a sinistra, il foglio al centro, le misure a destra.",
        "versioni": "Ultime versioni", "versioni_vuote": "Nessuna versione pubblicata.",
        "arrivo": "In arrivo", "arrivo_t": "App iOS in attesa di pubblicazione sull'App Store: BauInspector, PizzHub e Inventario.",
        "chi": "Chi sono",
        "chi_t": ["Sono Sandro, sviluppatore a Modena. digitARTI è il marchio con cui pubblico il mio software open source.",
                  "Per segnalare un problema o proporre un'idea, apri una issue nel repository del progetto."],
        "seguimi": "Gli aggiornamenti sono su", "e": "e",
        "g_titolo": "Grillo: screen reader e assistente vocale per Windows",
        "g_fatti": [("Sistema", "Windows 10 e 11"), ("Lingue", "Italiano e inglese"), ("Licenza", "GPL-3.0 o successiva")],
        "versione": "Versione",
        "g_stato_h": "A che punto è",
        "g_stato": "Grillo è in sviluppo. Lo proviamo io e, nell'uso reale, la redazione di Radio Risorse: sono tutti non vedenti, e gestiscono la radio e le loro attività quotidiane con lo screen reader. Altre prove così sono il contributo più utile: se qualcosa non va, aprimi una segnalazione.",
        "g_segnala": "Segnala un problema",
        "g_sicurezza": "Leggi che cosa installa, che cosa esce dal PC e che cosa è stato provato",
        "g_sicurezza_url": "https://github.com/digitARTI/Grillo/blob/main/docs/it/sicurezza-e-prove.md",
        "g_fa_h": "Che cosa fa",
        "g_fa": [("Legge lo schermo", "Finestre, pulsanti, campi e pagine web, mentre ti sposti con la tastiera. Fa l'eco di lettere e parole mentre scrivi e legge con l'OCR le scritte che il programma non comunica."),
                 ("Fa quello che chiedi a voce", "Apre programmi e cartelle, cerca file, imposta un timer, descrive la schermata. Prima di un'azione rischiosa, come inviare un messaggio, aspetta la tua conferma."),
                 ("Parla con una voce sola", "Se il lettore deve dire qualcosa mentre l'assistente parla, la risposta si ferma e poi riprende."),
                 ("Funziona anche senza rete", "Il lettore non ha bisogno di chiavi né di connessione. Per l'assistente scegli un servizio online oppure un modello sul tuo PC.")],
        "g_tasti_h": "I tasti per cominciare",
        "g_tasti_p": "Il tasto Grillo è Ins oppure Bloc Maiusc. I comandi seguono quelli di NVDA dove esistono.",
        "g_col": ("Tasti", "Che cosa succede"),
        "g_tasti": [("Ctrl + Alt + G", "Avvia Grillo"), ("Grillo + 1", "Apre l'elenco dei comandi"), ("Grillo + T", "Legge il titolo della finestra"),
                    ("Grillo + A", "Legge tutto il testo da qui in poi"), ("Grillo + V, tenuto premuto", "Parla all'assistente"),
                    ("H, nelle pagine web", "Va al titolo successivo"), ("K, nelle pagine web", "Va al collegamento successivo")],
        "g_inst_h": "Installarlo",
        "g_inst": ["Scarica l'installatore dalla pagina della versione più recente e aprilo.",
                   "Windows può avvisarti, perché l'installatore non è ancora firmato. La guida spiega come proseguire da tastiera e come controllare il file.",
                   "Avvia Grillo con Ctrl + Alt + G."],
        "g_guida": "Leggi la guida all'installazione", "g_guida_url": "https://github.com/digitARTI/Grillo/blob/main/README.it.md#installazione",
        "piede": "digitARTI, Modena.",
        "js": {"titolo": "titolo livello", "link": "collegamento", "img": "immagine", "inizio": "Premi H per il prossimo titolo, K per il prossimo collegamento.",
               "fine": "Non c'è altro in questa direzione.", "senzavoce": "Questo browser non ha una voce italiana sul dispositivo."},
        "barra": "Prova con screen reader", "b_prima": "Precedente", "b_dopo": "Successivo", "b_titolo": "Titolo", "b_link": "Collegamento", "b_voce": "Voce", "b_esci": "Esci",
        "b_aiuto": "H titolo, K collegamento, frecce su e giù un elemento alla volta, Maiuscolo per tornare indietro, Esc per uscire.",
    },
    "en": {
        "home": "/en/", "grillo": "/en/grillo/", "altra": "it", "altra_nome": "Italiano", "salta": "Skip to content",
        "titolo": "digitARTI: open source tools and accessibility",
        "descr": "Open source tools by Sandro, a developer in Modena, Italy: accessibility, developer tools and utilities.",
        "marchio": "digitARTI, home page", "nav": "Navigation",
        "voci": [("/en/#progetti", "Projects"), ("/en/grillo/", "Grillo"), ("/en/#versioni", "Releases"), ("/en/#chi-sono", "About")],
        "h1": "Open source tools and accessibility.",
        "intro": "I'm Sandro. I build a screen reader for Windows, tools for developers and everyday utilities. The code is public on GitHub.",
        "prova": "Browse like a screen reader user",
        "prova_nota": "Move one item at a time and read what someone who can't see the screen hears.",
        "grillo_sotto": "A screen reader and voice assistant for Windows, in one application.",
        "grillo_testo": "The reader tells you where you are as you move with the keyboard, and reads windows, documents and web pages. The assistant opens programs, finds files and describes the screen when you ask out loud.",
        "scopri": "About Grillo", "scarica": "Download Grillo", "codice": "Code on GitHub",
        "vedi": "See {} on GitHub",
        "aree": ("Accessibility", "Developer tools", "Utilities"),
        "arnia": ("Build an AI agent from a template or by connecting modules, entirely with the keyboard and a screen reader. For Windows and Mac.", "TypeScript, in development"),
        "turnlink": ("Lets coding agents (OpenCode, Codex, Claude Code) message each other across computers, and wakes idle sessions when a message arrives.", "JavaScript"),
        "websearch": ("Web search for assistants that use MCP, on your own server. Returns ranked results and clean page text, with no paid API.", "Python, MIT licence"),
        "altri": [("codecraft-skills", "66 refactorings and 22 design patterns as skills for coding agents."),
                  ("agent-workshop", "Brings a coding agent into an existing project, with quality checks and a token limit."),
                  ("jev-skill", "Research and skills for coordinating groups of small local models.")],
        "touch": ("An old iPad, a phone or any browser becomes the remote control for your Mac or PC: mouse, keys and 50 widgets. It runs on your home network, with no account and no cloud. The interface is in Italian.", "Python, MIT licence"),
        "touch_alt": "Touchbridge on a tablet and two phones: a dashboard with battery, processor, clock and weather, the widget catalogue and the media keys.",
        "tass": ("Documents, spreadsheets, page layout, photos, audio and video. Each tool is a single HTML file: open it in the browser, nothing to install.", "HTML, EUPL-1.2 licence"),
        "tass_alt": "Tassello laying out a flyer: the list of pages on the left, the sheet in the middle, the measurements on the right.",
        "versioni": "Latest releases", "versioni_vuote": "No releases yet.",
        "arrivo": "Coming up", "arrivo_t": "iOS apps waiting to be published on the App Store: BauInspector, PizzHub and Inventario.",
        "chi": "About",
        "chi_t": ["I'm Sandro, a developer in Modena, Italy. digitARTI is the name I publish my open source software under.",
                  "To report a problem or suggest an idea, open an issue in the project's repository."],
        "seguimi": "Updates are on", "e": "and",
        "g_titolo": "Grillo: screen reader and voice assistant for Windows",
        "g_fatti": [("System", "Windows 10 and 11"), ("Languages", "Italian and English"), ("Licence", "GPL-3.0 or later")],
        "versione": "Version",
        "g_stato_h": "Where it stands",
        "g_stato": "Grillo is in development. I test it, and so does the editorial team of Radio Risorse, in Italy, in real use: they are all blind, and run the radio and their daily activities with a screen reader. More testing like this is the most useful contribution: if something doesn't work, open an issue.",
        "g_segnala": "Report a problem",
        "g_sicurezza": "Read what it installs, what leaves the PC and what has been tried",
        "g_sicurezza_url": "https://github.com/digitARTI/Grillo/blob/main/docs/safety-and-testing.md",
        "g_fa_h": "What it does",
        "g_fa": [("Reads the screen", "Windows, buttons, fields and web pages, as you move with the keyboard. It echoes letters and words as you type, and uses OCR for text a program doesn't expose."),
                 ("Does what you ask out loud", "Opens programs and folders, finds files, sets a timer, describes the screen. Before a risky action, such as sending a message, it waits for you to confirm."),
                 ("Speaks with one voice", "If the reader has something to say while the assistant is talking, the answer pauses and then carries on."),
                 ("Works offline too", "The reader needs no keys and no connection. For the assistant, choose an online service or a model on your own PC.")],
        "g_tasti_h": "Keys to get started",
        "g_tasti_p": "The Grillo key is Insert or Caps Lock. Commands follow NVDA's where they exist.",
        "g_col": ("Keys", "What happens"),
        "g_tasti": [("Ctrl + Alt + G", "Starts Grillo"), ("Grillo + 1", "Opens the list of commands"), ("Grillo + T", "Reads the window title"),
                    ("Grillo + A", "Reads all the text from here on"), ("Grillo + V, held down", "Talks to the assistant"),
                    ("H, on web pages", "Goes to the next heading"), ("K, on web pages", "Goes to the next link")],
        "g_inst_h": "Installing it",
        "g_inst": ["Download the installer from the latest release page and open it.",
                   "Windows may warn you, because the installer isn't signed yet. The guide explains how to continue with the keyboard and how to check the file.",
                   "Start Grillo with Ctrl + Alt + G."],
        "g_guida": "Read the installation guide", "g_guida_url": "https://github.com/digitARTI/Grillo#installation",
        "piede": "digitARTI, Modena, Italy.",
        "js": {"titolo": "heading level", "link": "link", "img": "graphic", "inizio": "Press H for the next heading, K for the next link.",
               "fine": "Nothing more in this direction.", "senzavoce": "This browser has no English voice on the device."},
        "barra": "Screen reader trial", "b_prima": "Previous", "b_dopo": "Next", "b_titolo": "Heading", "b_link": "Link", "b_voce": "Voice", "b_esci": "Exit",
        "b_aiuto": "H heading, K link, up and down arrows one item at a time, Shift to go back, Esc to exit.",
    },
}


def guscio(l, t, percorso, altro_percorso, titolo, descr, corpo, classe):
    it, en = (percorso, altro_percorso) if l == "it" else (altro_percorso, percorso)
    voci = "".join(f'<li><a href="{u}"{" aria-current=page" if u == percorso else ""}>{n}</a></li>' for u, n in t["voci"])
    return f"""<!DOCTYPE html>
<!-- Generata da strumenti/genera.py: le modifiche si fanno li'. -->
<html lang="{l}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titolo}</title>
  <meta name="description" content="{descr}">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#161616" media="(prefers-color-scheme: dark)">
  <link rel="canonical" href="{SITO}{percorso}">
  <link rel="alternate" hreflang="it" href="{SITO}{it}">
  <link rel="alternate" hreflang="en" href="{SITO}{en}">
  <link rel="alternate" hreflang="x-default" href="{SITO}{en}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="/favicon-180.png">
  <link rel="me" href="https://mastodon.social/@digitarti">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITO}{percorso}">
  <meta property="og:title" content="{titolo}">
  <meta property="og:description" content="{descr}">
  <meta property="og:image" content="{SITO}/assets/brand/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preload" href="/assets/fonts/AtkinsonHyperlegibleNext.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="stylesheet" href="/assets/css/site.css">
  <script src="/assets/js/prova.js" defer></script>
</head>
<body class="{classe}">
  <a class="skip" href="#contenuto">{t["salta"]}</a>
  <header class="testata">
    <a class="marchio" href="{t["home"]}" aria-label="{t["marchio"]}">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="/assets/brand/logo-orizzontale-negativo.svg">
        <img src="/assets/brand/logo-orizzontale.svg" alt="" width="320" height="124">
      </picture>
    </a>
    <nav aria-label="{t["nav"]}"><ul>{voci}<li><a href="{altro_percorso}" hreflang="{t["altra"]}" lang="{t["altra"]}">{t["altra_nome"]}</a></li></ul></nav>
  </header>
  <main id="contenuto">
{corpo}
  </main>
  <footer class="piede">
    <img src="/assets/brand/simbolo-v2.svg" alt="" width="48" height="48">
    <p>{t["piede"]} {t["seguimi"]} <a rel="me" href="https://mastodon.social/@digitarti">Mastodon</a> {t["e"]} <a rel="me" href="https://bsky.app/profile/digitarti.github.io">Bluesky</a>.</p>
  </footer>
  <section class="barra" aria-label="{t["barra"]}" data-frasi="{escape(json.dumps(t["js"], ensure_ascii=False))}" hidden>
    <p class="barra__frase" aria-hidden="true"></p>
    <div class="barra__comandi">
      <button type="button" data-vai="prima">{t["b_prima"]}</button>
      <button type="button" data-vai="dopo">{t["b_dopo"]}</button>
      <button type="button" data-vai="titolo">{t["b_titolo"]}</button>
      <button type="button" data-vai="link">{t["b_link"]}</button>
      <button type="button" data-voce aria-pressed="false">{t["b_voce"]}</button>
      <button type="button" data-esci>{t["b_esci"]}</button>
    </div>
    <p class="barra__aiuto">{t["b_aiuto"]}</p>
  </section>
</body>
</html>
"""


def progetto(nome, repo, testo, nota, icona):
    return f"""        <li class="progetto">
          <img src="/assets/progetti/{icona}" alt="" width="72" height="72" loading="lazy">
          <div>
            <h3><a href="https://github.com/{repo}">{nome}</a></h3>
            <p>{testo}</p>
            <p class="nota">{nota}</p>
          </div>
        </li>"""


def vetrina(t, nome, repo, testo, nota, img, alt, w, h):
    return f"""        <li class="figura">
          <img src="/assets/progetti/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">
          <div>
            <h3><a href="https://github.com/{repo}">{nome}</a></h3>
            <p>{testo}</p>
            <p class="nota">{nota}</p>
          </div>
        </li>"""


def pagina_home(l, release):
    t = T[l]
    acc, dev, uti = t["aree"]
    righe = "\n".join(
        f'        <li><a href="{r["url"]}">{r["nome"]} {r["versione"]}</a> <time datetime="{r["data"]}">{data_estesa(r["data"], l)}</time></li>'
        for r in release[:5])
    altri = "\n".join(f'        <li><h3><a href="https://github.com/svitaTLCO/{n}">{n}</a></h3> <p>{d}</p></li>' for n, d in t["altri"])
    corpo = f"""    <section class="apertura">
      <img class="apertura__schizzi" src="/assets/brand/schizzi-apertura.svg" alt="">
      <h1>{t["h1"]}</h1>
      <p class="intro">{t["intro"]}</p>
      <div class="prova" hidden>
        <button type="button" class="tasto" data-prova>{t["prova"]}</button>
        <p>{t["prova_nota"]}</p>
      </div>
    </section>

    <div id="progetti">
    <section class="area area--verde" aria-labelledby="accessibilita">
      <h2 id="accessibilita">{acc}</h2>
      <div class="primo">
        <img src="/assets/progetti/grillo.png" alt="" width="128" height="128">
        <div>
          <h3><a href="{t["grillo"]}">Grillo</a></h3>
          <p class="primo__sotto">{t["grillo_sotto"]}</p>
          <p>{t["grillo_testo"]}</p>
          <p class="azioni"><a class="tasto" href="{t["grillo"]}">{t["scopri"]}</a> <a href="https://github.com/digitARTI/Grillo/releases/latest">{t["scarica"]}</a></p>
        </div>
      </div>
      <ul class="progetti">
{progetto("Arnia", "digitARTI/Arnia", *t["arnia"], "arnia.svg")}
      </ul>
    </section>

    <section class="area area--rosso" aria-labelledby="utility">
      <h2 id="utility">{uti}</h2>
      <ul class="figure">
{vetrina(t, "Touchbridge", "digitARTI/touchbridge", *t["touch"], "touchbridge.webp", t["touch_alt"], 960, 740)}
{vetrina(t, "Tassello", "svitaTLCO/tassello", *t["tass"], "tassello.webp", t["tass_alt"], 1280, 800)}
      </ul>
    </section>

    <section class="area area--blu" aria-labelledby="sviluppatori">
      <h2 id="sviluppatori">{dev}</h2>
      <ul class="progetti progetti--due">
{progetto("turnlink", "digitARTI/turnlink", *t["turnlink"], "turnlink.svg")}
{progetto("websearch-mcp", "digitARTI/websearch-mcp", *t["websearch"], "websearch-mcp.svg")}
      </ul>
      <ul class="altri">
{altri}
      </ul>
    </section>
    </div>

    <div class="coda">
    <section aria-labelledby="versioni">
      <h2 id="versioni">{t["versioni"]}</h2>
      <ul class="versioni">
{righe or "        <li>" + t["versioni_vuote"] + "</li>"}
      </ul>
      <h2>{t["arrivo"]}</h2>
      <p>{t["arrivo_t"]}</p>
    </section>
    <section aria-labelledby="chi-sono">
      <h2 id="chi-sono">{t["chi"]}</h2>
      {"".join(f"<p>{p}</p>" for p in t["chi_t"])}
    </section>
    </div>"""
    return guscio(l, t, t["home"], T[t["altra"]]["home"], t["titolo"], t["descr"], corpo, "home")


def pagina_grillo(l, release):
    t = T[l]
    g = next((r for r in release if r["nome"] == "Grillo"), None)
    fatti = list(t["g_fatti"])
    if g:
        fatti.insert(0, (t["versione"], f'{g["versione"]}, {data_estesa(g["data"], l)}'))
    corpo = f"""    <section class="scheda">
      <img src="/assets/progetti/grillo.png" alt="" width="128" height="128">
      <div>
        <h1>Grillo</h1>
        <p class="intro">{t["grillo_sotto"]}</p>
        <p class="azioni"><a class="tasto" href="https://github.com/digitARTI/Grillo/releases/latest">{t["scarica"]}</a> <a href="https://github.com/digitARTI/Grillo">{t["codice"]}</a></p>
        <dl class="fatti">{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in fatti)}</dl>
      </div>
    </section>

    <section class="blocco">
      <h2>{t["g_fa_h"]}</h2>
      <div class="funzioni">
{"".join(f"        <div><h3>{k}</h3><p>{v}</p></div>{chr(10)}" for k, v in t["g_fa"])}      </div>
    </section>

    <section class="blocco">
      <h2 id="tasti">{t["g_tasti_h"]}</h2>
      <div>
        <p>{t["g_tasti_p"]}</p>
        <table aria-labelledby="tasti">
          <thead><tr><th scope="col">{t["g_col"][0]}</th><th scope="col">{t["g_col"][1]}</th></tr></thead>
          <tbody>
{"".join(f'            <tr><th scope="row">{k}</th><td>{v}</td></tr>{chr(10)}' for k, v in t["g_tasti"])}          </tbody>
        </table>
        <div class="prova" hidden>
          <button type="button" class="tasto" data-prova>{t["prova"]}</button>
          <p>{t["prova_nota"]}</p>
        </div>
      </div>
    </section>

    <section class="blocco">
      <h2>{t["g_inst_h"]}</h2>
      <div>
        <ol>{"".join(f"<li>{p}</li>" for p in t["g_inst"])}</ol>
        <p><a href="{t["g_guida_url"]}">{t["g_guida"]}</a></p>
      </div>
    </section>

    <section class="blocco">
      <h2>{t["g_stato_h"]}</h2>
      <div>
        <p>{t["g_stato"]}</p>
        <p><a href="{t["g_sicurezza_url"]}">{t["g_sicurezza"]}</a></p>
        <p><a href="https://github.com/digitARTI/Grillo/issues">{t["g_segnala"]}</a></p>
      </div>
    </section>"""
    return guscio(l, t, t["grillo"], T[t["altra"]]["grillo"], t["g_titolo"], t["grillo_sotto"], corpo, "pagina-grillo")


def main():
    if "--release" in sys.argv[1:]:
        aggiorna_release()
    release = json.loads(DATI.read_text(encoding="utf-8"))
    for l in T:
        for percorso, pagina in ((T[l]["home"], pagina_home), (T[l]["grillo"], pagina_grillo)):
            file = RADICE / percorso.strip("/") / "index.html"
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(pagina(l, release), encoding="utf-8")
            print(file.relative_to(RADICE))


if __name__ == "__main__":
    main()
