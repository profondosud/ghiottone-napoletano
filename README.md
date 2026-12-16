# Il Ghiottone Napoletano — sito

Sito statico in tre lingue (ES, IT, EN): Home, Carta, Locali. Pubblicato da GitHub Pages dalla cartella `docs/`.

## Cosa modificare
| Cosa | File |
|---|---|
| Piatti, prezzi, allergeni, bevande | `data/menu.py` |
| Telefoni, indirizzi, orari, social | `data/site_data.py` |
| Testi nelle tre lingue | `data/texts.py` |
| Grafica e animazioni | `src/style.css`, `src/app.js` |

Dopo ogni modifica: `python3 build.py` (rigenera `docs/`), poi commit e push. Non modificare a mano gli HTML in `docs/`.

## Passaggio al dominio definitivo
1. In `data/site_data.py` mettere `DEMO = False` (toglie il `noindex`) e rigenerare.
2. Collegare il dominio al nuovo hosting. Il sito usa percorsi relativi: funziona su qualsiasi hosting statico.
3. Reindirizzare i vecchi indirizzi: `/nuestra-historia` e `/galeria` → `/`, `/contacto` → `/sedes/`, PDF delle carte → `/carta/`.

## Da confermare con il ristorante
- WhatsApp attivo su 603 687 272 (Valencia) e 626 070 763 (L'Eliana)
- Chiusura ven-dom a Valencia: il vecchio sito dice 00:00, Google 23:30 (`chiude_we` in `data/site_data.py`)
- Pedido online (ghiottone.priorhq.com): non risponde, per questo non è linkato
- Vini: la carta online è di novembre 2023
- Allergeni: carta del locale e volantino non coincidono per crocchè e arancino (sedano) e tiramisù (frutta a guscio). Il sito mostra l'unione dei due.

Animazioni: GSAP (ScrollTrigger, SplitText) e Lenis, in locale. Font: Bricolage Grotesque e Figtree (licenza OFL), in locale. Nessun cookie né servizio esterno caricato.

## Telefoni e tablet
Su schermi touch (`.lite`) non si caricano GSAP né Lenis: le animazioni usano solo `transform` e `opacity`, e la hero scorre con CSS `animation-timeline`. Non aggiungere qui `clip-path`, maschere o effetti ricalcolati a ogni scroll: sono quelli che facevano andare la pagina a scatti.
La foto hero da telefono è `hero-movil-900/1400.webp`, con la sfumatura già dentro l'immagine: se cambia la foto, va rigenerata.
Gli ordini online aprono WhatsApp (`pedido()` in `build.py`).
