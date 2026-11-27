# Quiz funghi epigei

Web app per esercitarsi al test di abilitazione alla raccolta e commercializzazione dei funghi epigei spontanei della Regione Marche (L.R. 18/2022).
Le domande e le risposte corrette vengono dall'Allegato B (aggiornamento 2026), `domande2026.pdf`.
Le foto sono quelle ufficiali della prova di riconoscimento delle specie.

## Modalità

Il menu ⋮ in alto a destra porta a qualsiasi modalità senza tornare alla home.

- **Simulazione esame**: 30 domande a caso, 30 minuti. Si supera con al massimo 3 errori; le domande senza risposta contano come errori. Alla fine mostra il risultato e la correzione.
- **Allenamento rapido**: una domanda a caso alla volta, con la risposta giusta mostrata subito. Dopo 3 secondi passa da sola alla domanda successiva (oppure tocca "Prossima"). Pensata per il telefono.
- **Provale tutte**: tutte le domande, in ordine casuale e senza ripetizioni (le domande stampate due volte nel PDF compaiono una volta sola). Il browser ricorda quelle già fatte (in `localStorage`), quindi si può riprendere da dove si era rimasti. Alla fine si possono riprovare solo le sbagliate o ricominciare da capo.
- **Riconosci il fungo**: una foto e tre nomi di specie, scegli quello giusto. Dopo la risposta mostra il nome, il nome comune e se la specie è commestibile, sospetta, tossica o velenosa (mortale). Le specie sono quelle degli elenchi ufficiali 2a (velenose mortali), 2b (tossiche) e 2c (commestibili), le stesse della prova di riconoscimento all'esame. Il nome è quello dell'elenco ufficiale; se oggi la specie ha un altro nome, compare accanto.
- **Allenamento rapido (con foto)**: le domande ufficiali che riguardano una specie precisa, con la foto di quella specie.
- **Galleria delle specie**: tutte le specie della prova di riconoscimento in ordine alfabetico, ognuna con foto, nome scientifico, nome comune e commestibilità. In alto si possono mostrare solo le commestibili, le tossiche o le velenose. Tocca una foto per aprirla in grande insieme alle altre foto della stessa specie.

## Struttura

- `site/`: la web app statica (HTML, CSS con [Picnic CSS](https://picnicss.com), JavaScript senza dipendenze).
- `site/questions.json`: le domande estratte dal PDF, senza risposte.
- `site/answers.json`: le risposte corrette, come lettere (`{"A1": "B", ...}`), da confrontare direttamente con le griglie alle pagine 44–46 del PDF.
- `site/species.json` e `site/photos/`: specie e foto, generate da `tools/import_photos.py` a partire da `tools/species.tsv` e `tools/photos.tsv`.
- `tools/extract_questions.py`: rigenera `site/questions.json` e `site/answers.json` dal PDF.

## Foto e fonti

Tutte le foto sono quelle ufficiali della prova di riconoscimento, divise negli elenchi 2a, 2b e 2c, e sono usate con il permesso degli autori.
Sotto ogni foto c'è il nome dell'autore, lo stesso stampato sulla foto.
Le foto non sono coperte dalla licenza del codice.

- `tools/species.tsv`: l'elenco delle specie, con elenco ufficiale, nome attuale, nome comune, sosia e commestibilità.
- `tools/photos.tsv`: per ogni file originale, la specie e l'autore.
- `site/species.json`: generato dai due file precedenti.

La commestibilità segue l'elenco ufficiale: 2a velenosa mortale, 2b tossica, 2c commestibile.
Per le altre specie citate nel PDF (senza foto) viene dalle risposte del PDF, altrimenti dalla classificazione italiana corrente.
È solo un aiuto allo studio: non sostituisce l'ispettorato micologico.

Per reimportare le foto (serve Pillow), indica la cartella con gli originali:

```sh
python3 tools/import_photos.py ~/Downloads/funghi
```

Lo script si ferma con un errore se un file non è in `tools/photos.tsv` o se una specie degli elenchi resta senza foto.
Le foto doppie sono escluse in `PHOTO_SKIP`, dentro lo script.

## Rigenerare le domande

Serve `pdftotext` (pacchetto `poppler-utils`).

```sh
python3 tools/extract_questions.py domande2026.pdf site/questions.json site/answers.json
```

Il primo file contiene le domande, il secondo la lettera della risposta corretta per ogni domanda, nello stesso ordine.
Lo script si ferma con un errore se una domanda non ha 3 risposte o non ha la risposta corretta nella griglia.
Il PDF contiene alcuni errori di battitura evidenti, per esempio "sporta" al posto di "sporata" nella domanda Cl1. Lo script li corregge con la tabella `TEXT_FIXES`: ogni riga indica la domanda, il testo sbagliato e quello corretto. Se una correzione non trova più il testo sbagliato, lo script si ferma con un errore. Le risposte ufficiali non vengono mai cambiate.
Nell'edizione 2024 la domanda Cc8 compariva due volte e la seconda veniva scartata; l'edizione 2026 l'ha tolta. Le domande e le risposte delle due edizioni sono identiche.

## Provare in locale

```sh
python3 -m http.server -d site 8000
```

Poi apri http://localhost:8000.

## Pubblicazione

Ogni push su `main` pubblica `site/` su GitHub Pages tramite `.github/workflows/pages.yml`.
Nelle impostazioni del repository, in **Settings → Pages**, imposta **Source** su **GitHub Actions**.
