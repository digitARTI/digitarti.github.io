# digitARTI: identità visiva

Approvata da Sandro il 13 dicembre 2026. Questo documento è il riferimento per sito, profili, copertine e stampa.

## Il concetto

digitARTI raccoglie i progetti di un artigiano digitale che crea soluzioni su misura, oggi con l'aiuto dell'AI. L'AI è lo strumento, non il soggetto: niente estetica da "startup AI" (gradienti, robot, scintille).

Il simbolo è una tavolozza col pennello disposti come il **tasto di accensione I/O**: il pennello è la I (o l'1), la tavolozza è la O (o lo 0). Input/output, 1 e 0: la materia dell'informatica diventa lo strumento del pittore.

Le **macchie di colore sono rosso, verde e blu**, i tre canali RGB dei pixel. Non sono decorazione: sono parte del concetto e del segno. Mai viola.

## Il simbolo

| File | Uso |
|---|---|
| `export/simbolo-v2.svg` / `-negativo.svg` | fonte vettoriale, fondo chiaro / scuro |
| `export/simbolo-v2-{64…1024}.png` | PNG trasparenti |
| `export/avatar-github-500.png`, `avatar-scuro-500.png` | avatar dei profili (margine per il ritaglio tondo) |
| `export/favicon.svg`, `favicon-*.png`, `favicon.ico` | favicon semplificata: tre macchie piene al posto degli schizzi |

Regole:
- La geometria I/O non si tocca: cerchio aperto in basso a sinistra, pennello a 45° con punta a fiamma che esce dall'apertura, foro del pollice in alto a sinistra.
- Gli schizzi stanno sopra il bordo in alto a destra, nell'ordine blu, verde, rosso.
- Sotto i 48 px si usa la favicon semplificata, non il simbolo con gli schizzi.
- Si rigenera con `lavoro/genera_simbolo.py v2`: le modifiche si fanno lì, non a mano sugli export.

## Il logo esteso

`export/logo-orizzontale.svg` (intestazioni, README, banner) e `export/logo-verticale.svg` (copertine quadrate, stampa), con le versioni `-negativo` e i PNG. La scritta è **Comfortaa 300**, tratto uniforme, "digit" minuscolo e "ARTI" maiuscolo, già convertita in tracciati. Sotto i 40 px di altezza si usa il solo simbolo.

## Colori

### Schermo

| Nome | Hex | Uso |
|---|---|---|
| Blu RGB | `#1E5BFF` | grafica, link su fondo chiaro (contrasto 5,3) |
| Verde RGB | `#00A651` | solo grafica (3,2 sul bianco: non per testo) |
| Rosso RGB | `#E3001B` | grafica, avvisi (4,9) |
| Inchiostro | `#2A2A2A` | testo, segno del simbolo |
| Grigio | `#6B6B6B` | testo secondario (5,3) |
| Carta | `#FFFFFF` | fondo chiaro |
| Notte | `#161616` | fondo scuro |
| Verde testo | `#00813F` | testo verde su chiaro (5,0) |
| Blu su scuro | `#6B93FF` | link su fondo scuro (6,2) |
| Rosso su scuro | `#FF5A66` | avvisi su fondo scuro (6,0) |

Ogni testo rispetta almeno il livello AA (4,5:1). I colori RGB pieni non si sfumano e non si mescolano in gradienti.

### Stampa (da confermare con una prova)

| Colore | CMYK | Pantone |
|---|---|---|
| Blu | 100 / 55 / 0 / 0 | 2935 C |
| Verde | 90 / 0 / 100 / 0 | 355 C |
| Rosso | 0 / 100 / 100 / 0 | 485 C |
| Inchiostro | 0 / 0 / 0 / 90 | Black 7 C |

Il magenta del blu resta basso perché il blu non vada verso il viola (il difetto del vecchio biglietto).

## Caratteri

- **Titoli e marchio:** Comfortaa (pesi 300-500).
- **Testi:** Atkinson Hyperlegible Next, progettato per la leggibilità con la vista bassa: coerente con i progetti per l'accessibilità.
- Entrambi con licenza SIL OFL, file in `font/`. Atkinson non ha il carattere freccia "→": usare un'icona.

## Voce

Tecnica e contemporanea, in prima persona col nome ("Sono Sandro…") sotto il marchio digitARTI. Frasi brevi e concrete: cosa fa il progetto, per chi, con quale stack. Niente tono romantico o narrativo, niente metafore di bottega nei testi (il concetto di artigiano vive nel simbolo, non nella copy). I progetti si mostrano, non si vendono: niente pagina servizi né preventivi. La firma è "Un progetto digitARTI" ("A digitARTI project"); "showroom" non si usa nei testi.

## Identità dei progetti

Ogni progetto ha una sua identità (icona, colori, intestazione del README) e la firma digitARTI comune:

- **Icona propria.** Dove manca la si genera con un modello esterno e la si ricostruisce in vettoriale (`lavoro/loghi_progetti.py`, file in `export/progetti/`). Copie per le anteprime in `lavoro/progetti/icone/`.
- **Colore d'area** negli schizzi: blu agenti e tooling, verde accessibilità, rosso utility.
- **README:** intestazione del progetto, glancecard sotto l'intestazione (workflow `glancecard.yml` nel repo, ramo `glancecard`, come Grillo) e in fondo il piè di pagina con il logo digitARTI chiaro/scuro e "Un progetto digitARTI. Human in the loop, agents in the build."
- **Anteprima social** 1280×640 (`lavoro/anteprime_repo.py`, file in `export/repo/`), caricata a mano da Settings > Social preview.

## Immagini per i post

1600×900 (16:9: Bluesky e Mastodon non le ritagliano), generate da `lavoro/modelli_post.py` in `export/post/`. Da `docs/brand`:

```bash
python3 lavoro/modelli_post.py versione <progetto> <versione> "novità 1" "novità 2"
python3 lavoro/modelli_post.py nuovo <progetto> "cosa fa, in una riga"
python3 lavoro/modelli_post.py prima-dopo <progetto> "titolo" prima.png dopo.png
```

`--scuro` per il fondo scuro. `<progetto>` è il nome dell'icona in `lavoro/progetti/icone/` (es. `grillo`, `websearch-mcp`); un progetto nuovo va aggiunto ad `AREA` e `NOMI` nello script. Le novità stanno in poche righe brevi: il resto va nel testo del post, insieme al testo alternativo dell'immagine.

## Cosa non fare

- Rendere illeggibile l'I/O (ruotare il pennello, chiudere il cerchio, spostare l'apertura).
- Usare il viola, o sfumature e gradienti al posto dei tre RGB pieni.
- Usare immagini con filigrana o con licenza non commerciale.
- Pubblicare una nuova versione del simbolo senza averla prima mostrata a Sandro.
- Pubblicare le foto di riferimento (tatuaggio, biglietto): restano in `riferimenti/`, solo in questo repo locale.
