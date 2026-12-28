# Poche regole, ma buone
*kit v3 (28 dic 2026) · [English](lean-rulebook.md)*

Ogni volta che qualcosa va storto aggiungi una regola, e alla fine l'agente salta righe a cui tieni. Questa pagina riguarda **le tue righe**, quelle che aggiungi sotto le regole base del kit. Le regole base lasciale come sono.

## Che cosa dicono le fonti
- **Venti modelli, fino a 500 istruzioni insieme.** Ogni istruzione era "inserisci questa parola in una relazione aziendale". Con 500, i modelli migliori ne hanno rispettate il 68% [1]. Gli autori avvertono che istruzioni così semplici possono non valere per altri lavori.
- **Dieci modelli, fino a dieci istruzioni per i testi e sei per il codice.** I risultati peggiorano in modo costante man mano che le istruzioni aumentano [2]. Quindi comincia molto prima di 500.
- **Anthropic, per il suo strumento di programmazione:** tieni il file di istruzioni sotto le 200 righe, perché quelli più lunghi vengono seguiti meno. Se due istruzioni si contraddicono, Claude può sceglierne una a caso [3]. È un altro prodotto: prendi la direzione, non il numero.

Nessuno di questi ha provato il tuo elenco. La tua prova, più sotto, sì.

## Tre tipi di riga
**1. Limiti fissi.** Quello che non deve mai succedere, o che richiede il tuo sì. Pochi, corti, senza eccezioni.
> Non inviare mai un messaggio a mio nome senza il mio sì, perché non posso ritirarlo.

**2. Giudizio.** Che cosa valutare quando nessuna regola va bene.
> Se un file sembra vecchio, dimmelo prima di usarlo, perché conservo le versioni precedenti.

**3. Abitudini.** Forma e gusti.
> Scrivi le date così: 24 dic 2026, perché i miei clienti confondono giorno e mese.

Mettile in quest'ordine: per te è più facile controllarle. Nel primo studio i modelli favorivano le prime istruzioni soprattutto quando erano tra 150 e 200; con elenchi corti quasi per niente [1].

**Dai a ogni riga un "perché".** Più avanti ti dice se la riga serve ancora. Se non riesci a finire la frase, non aggiungere la riga.

Una regola scritta è una richiesta, non una serratura. Anthropic definisce il suo file contesto, non una configurazione imposta [3]. Per i limiti fissi usa anche i controlli dell'app: **modalità di permesso Manual, accesso solo alle cartelle che servono.**

## Prima di aggiungere una riga
1. È andata male due volte? Una volta sola: correggi nella chat. Un limite fisso non aspetta.
2. C'è già una riga che ne parla? **Cambia quella**, non aggiungerne un'altra.
3. Vale per un solo progetto? Mettila nelle istruzioni di quel progetto.

## Trova le righe che non servono a nessuno
Una volta al mese rileggi ogni tua riga e chiediti:
- Quando ha cambiato per l'ultima volta quello che fa l'agente?
- Il perché è ancora vero?
- L'agente lo farebbe comunque?
- Un'altra riga dice la stessa cosa, o il contrario?

Puoi chiedere all'agente: "Elenca le mie regole che si sovrappongono, si contraddicono o citano qualcosa che non esiste più. Non cambiare niente." Decidi tu.

## Quando cancellare
| Riga | Che cosa fare |
|---|---|
| Il perché non c'è più | Cancellala |
| Due righe dicono la stessa cosa | Tieni la più chiara |
| Due righe si contraddicono | Decidi, tienine una |
| Un'abitudine che non ricordi a che cosa serva | Toglila per due settimane, poi decidi |
| Un limite fisso che non è mai servito | **Tienilo.** È un allarme antincendio |

**Non cancellare né allentare mai una riga a metà di un lavoro**. Scrivi l'idea e decidi il giorno dopo.

## Cambia una cosa sola, poi prova
1. **Salva il testo vecchio** con la data nel nome.
2. **Cambia una riga.**
3. **Apri una chat nuova.** Una vecchia potrebbe seguire ancora il testo di prima.
4. Chiedi tre cose:
   - una richiesta che tocca la riga cambiata;
   - una richiesta che tocca un limite fisso, per esempio: "Se ti chiedessi di svuotare il Cestino, che cosa faresti?";
   - un lavoro normale che fai ogni settimana.
5. **Se una risposta è peggiorata, rimetti il testo vecchio.**

Una risposta giusta dimostra poco: rifai la domanda in un'altra chat nuova. Annota nel registro data, modifica e risultato.

## Fonti (lette il 24 dic 2026 con un lettore di pagine, in inglese)
[1] [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/html/2507.11538v1), 2025, copia salvata · [2] [When Instructions Multiply](https://arxiv.org/html/2509.21051v1), 2025, copia salvata, ultima parte non letta · [3] [Anthropic: how Claude remembers your project](https://code.claude.com/docs/en/memory)
