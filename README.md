# 🎩 Mr. Svale

Gioco di parole segrete e bluff da fare in salotto con **un solo telefono** che passa di mano in mano.
Funziona offline dopo la prima apertura. Si installa come app (Condividi → Aggiungi a Home).

**Gioca:** https://svale04.github.io/mrsvale/

- `index.html` — tutto il gioco (CSS e JS inline). Ad ogni modifica aggiornare `VERSION`.
- `words.js` — il dizionario: 500 coppie, 1000 parole. Modificabile a mano.
- `tools/check_words.py` — controlla che le parole siano 1000, tutte diverse.
- `sw.js` — service worker per l'uso offline.
