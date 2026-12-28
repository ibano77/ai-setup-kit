# Perché l'hai fatto?
*kit v3 (28 dic 2026) · [English](why-did-you-do-that.md)*

L'agente fa qualcosa di strano. Gli chiedi perché e ricevi un motivo chiaro e gentile. **Può non essere quello vero.** Non è detto che menta: può non avere modo di saperlo.

## Che cosa è stato provato
- **2023, due modelli di allora.** I ricercatori hanno nascosto una spinta nella domanda, per esempio facendo in modo che in tutti gli esempi la risposta giusta fosse "(A)". I modelli spesso la seguivano e davano altri motivi. Su 426 spiegazioni di risposte influenzate in questo modo, solo 1 nominava apertamente la spinta [1]. Nel caso peggiore, quando la domanda stessa suggeriva una risposta sbagliata, le risposte giuste sono scese dal 60% al 23%.
- **2025, Anthropic, modelli che mostrano il ragionamento.** Hanno infilato un suggerimento sulla risposta. Quando i modelli lo usavano, quello di Anthropic lo ammetteva in media il 25% delle volte, quello di un'altra azienda il 39% [2]. Situazioni un po' artificiose, dicono gli autori.
- **2026, un esempio da uno studio più recente.** Un modello piccolo doveva scegliere due serie da un elenco di 14. Ha scelto la prima 30 volte su 30, dicendo che era stata "un grande successo". Spostata in fondo all'elenco, la stessa serie è stata scelta 4 volte su 30 [3]. Contava soprattutto la posizione.

Questo non misura la tua AI, ma il punto resta: **un motivo è un'ipotesi da verificare, non una prova.**

## Che cosa chiedere, invece
"Perché?" serve ancora, per avere idee. Poi chiedi cose che puoi controllare:
- "Da quale file o messaggio l'hai preso? Copia la riga."
- "Che passi hai fatto, in ordine?" Confronta con i file.
- "Dammi tre cause possibili e come provare ciascuna."

**Non cambiare una regola solo per quello che dice l'agente.** Prova.

## La prova: una cosa sola, accesa e spenta
Esempio: l'agente scrive preventivi troppo lunghi. Dice che è per la tua regola "sii completo".

1. **Scegli un solo sospetto:** quella regola.
2. **Scegli un solo compito**, sempre con le stesse parole e un cliente inventato.
3. **Decidi che cosa conti** prima di cominciare: "più di una pagina, sì o no".
4. **Fallo cinque volte con la regola e cinque senza**, alternando: con, senza, con, senza. **Ogni volta una chat nuova.** Se l'app ha una memoria tra le chat, spegnila per la prova.
5. **Non cambiare altro:** stesso modello, stessi file, stesse impostazioni.

**Non fare la prova spegnendo una regola di sicurezza.** Per quelle, chiedi che cosa farebbe; non farglielo fare.

| Tentativo | Con la regola | Senza la regola |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| **Totale "sì"** | /5 | /5 |

**Poi rimetti la regola** finché non decidi.

## Come leggere il risultato
- **5 contro 0:** molto probabilmente la regola conta. Per puro caso succede meno di una volta su 100 prove.
- **4 contro 1:** non basta. Per puro caso una differenza così, o più grande, esce circa una volta su 5 prove. Fai altri dieci tentativi.
- **Quasi uguale:** probabilmente la causa non è la regola, qualunque cosa dica l'agente. Prova con un altro sospetto.

Un tentativo solo non dimostra niente: la stessa domanda può avere risposte diverse. Ma dieci consumano un po' del tuo piano: falli solo per cose che succedono spesso o che ti costano.

**Annota il risultato, non la spiegazione:** data, che cosa hai spento, i due totali.

## Fonti (lette il 24 dic 2026 con un lettore di pagine, in inglese, copie salvate)
[1] [Language Models Don't Always Say What They Think](https://arxiv.org/pdf/2305.04388), Turpin e altri, 2023, ultime appendici non lette · [2] [Anthropic: Reasoning models don't always say what they think](https://www.anthropic.com/research/reasoning-models-dont-say-think), aprile 2025 · [3] [Would this change your answer?](https://arxiv.org/pdf/2608.16747), agosto 2026, esempio in appendice

I numeri "una volta su" sono un nostro calcolo (test esatto di Fisher, a due code).
