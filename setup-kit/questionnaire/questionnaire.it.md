# Domande per la configurazione · kit v3 (28 dic 2026)

> Traduzione italiana di [questionnaire.md](questionnaire.md). In caso di differenze vale la versione inglese.

Alla **domanda zero** rispondi tu, adesso: bastano due minuti. Il resto non va preparato: te lo chiede più avanti `/kit-setup`, nell'app, al massimo quattro domande per volta. Fai solo l'[Avvio rapido](../../QUICKSTART.it.md)? Ti basta la domanda zero.

**Hai fretta? Usa i valori predefiniti**, indicati qui sotto con "predefinito". In `/kit-setup` scegli **(1a) usa i valori predefiniti**.

Qui nessuna domanda chiede una password, un numero di conto, un indirizzo o un importo. **Non scriverli mai in una risposta.**

## Domanda zero

### Prima, quattro domande da sì o no
| Domanda | Sì | No |
|---|---|---|
| Questo computer è un Mac? | Vai avanti | Fai l'Avvio rapido, passi da 1 a 4, e fermati lì. La parte del kit che usa una cartella è per i Mac |
| Puoi deciderne tu le impostazioni? | Vai avanti | **Chiedi prima al proprietario** (famiglia, ufficio). Dagli [la pagina per chi ti aiuta](../../docs/for-your-helper.it.md) |
| Lo usano anche altre persone? | Ognuno deve avere il proprio account macOS. **Se usate tutti lo stesso account, fermati** e prima crea il tuo, o chiedi al proprietario di farlo | Vai avanti |
| L'agente vedrà dati di altre persone (clienti, pazienti, alunni, donatori)? | Tutto quello che l'agente apre viene elaborato sui server del fornitore. I dati di clienti, pazienti, alunni, cittadini o soci, anche se fai il volontario: **lasciali fuori**, anche i soli nomi. Essere il proprietario dello studio o dell'attività, o un professionista, non basta per cambiare: prima serve una risposta scritta di un consulente privacy o di un avvocato che non sia tu, e in un ufficio, una scuola o un'associazione anche il sì di chi la dirige. Il sì del cliente da solo non basta. I dati di amici o parenti: chiedi a loro. | Vai avanti |

### Poi tre scelte
- Q0a In che cosa deve aiutarti per prima cosa? (posta e calendario · documenti e file · una piccola attività o associazione · ricerca · programmazione · non lo so ancora, predefinito)
- Q0b Quanto ti trovi a tuo agio con le impostazioni del computer? (le evito, predefinito · seguo passi chiari · ho competenze tecniche)
- Q0c Il fornitore può usare le tue chat per addestrare i suoi modelli? (no, predefinito: lo disattivi durante la configurazione · sì · decido dopo). **Finché non lo disattivi, l'addestramento può essere attivo.** "No" vale per le chat nuove, da quel momento; le chat che valuti, o segnalate per sicurezza, possono comunque essere usate.

### Dove finiscono le tue risposte
Non le raccoglie nessuno. Copia queste righe in una tua nota e compilale. Non scrivere nomi.
```
Mac: sì/no · Decido io: sì/no · Condiviso: sì/no · Dati di altre persone: sì/no
Q0a: ______ · Q0b: ______ · Q0c: ______
```
Q0c ti serve quando imposti l'interruttore dell'addestramento, Q0b se te la chiede `/kit-setup`. Le risposte che dai a `/kit-setup` vengono elaborate sui server di Anthropic e salvate sul tuo Mac, in `_KIT/kit-setup.json`. Finiscono anche nei comandi completati, quindi nel tuo account Claude quando li carichi.

### Che cosa cambia con le tue risposte
| Risposta | Che cosa cambia |
|---|---|
| Q0a, qualsiasi | Da quale riga della [tabella dei costi](../costs/costs.it.md) partire. Per la parte del kit che usa una cartella serve un piano Claude a pagamento |
| Q0a "una piccola attività o associazione" | **Per ora niente dati dei clienti**: vedi la quarta domanda da sì o no. Nell'UE un piano personale potrebbe non permettere l'uso per lavoro: vedi la [tabella dei costi](../costs/costs.it.md). Con i valori predefiniti hai un canale; più avanti rilancia `/kit-setup` per aggiungerne uno per ambito di lavoro. La cartella cloud condivisa (Q13) è una scelta a parte; non metterci dati dei clienti |
| Q0b "le evito" | Profilo **Uso quotidiano**: l'Avvio rapido ti basta. Se più avanti fai la configurazione completa: valori predefiniti, nessun watcher, e al passo 8 della guida carica solo `check`, `sitrep` e `skills` |
| Q0b "seguo passi chiari" o "ho competenze tecniche" | Profilo **Professionista autonomo**: parti dalle stesse tre skill, le altre quando ti servono; il watcher lo decidi tu |
| Q0c "no" | Disattivi l'addestramento al passo 2 dell'Avvio rapido (passo 4 della configurazione completa), prima della prima chat vera |

Il kit è per una persona su un Mac. Un collega che lo vuole fa la sua configurazione, con il suo account.

## Che cosa chiede `/kit-setup` (da consultare, non da preparare)

Un **canale** è una chat su un solo argomento, con la sua cartella. Una **skill** è un piccolo file di istruzioni che aggiunge un comando. Il **watcher** è un piccolo programma in background che controlla lo stato del Mac.

| # | Domanda | Predefinito | A che cosa serve |
|---|---|---|---|
| Q1 | Un codice breve da usare al posto del tuo nome | le tue iniziali | ti indica nei file e nei registri |
| Q2 | Altre persone il cui Claude scambia file con il tuo (codici) | nessuna | una cartella per ognuna. Non per i clienti, né per i colleghi che non hanno una configurazione così |
| Q3 | Un agente solo cloud che esegue attività per te | nessuno | dove vanno i suoi file |
| Q4 | Fuso orario | dall'app | gli orari nei registri |
| Q5 | La cartella dei progetti su questo Mac | `~/Documents/00 - CLAUDE PROJECTS` (dentro Documenti) | l'unica cartella che Claude può aprire |
| Q6 | Nomi delle due cartelle dei messaggi | POSTOFFICE, BRIDGE | POSTOFFICE sta sul tuo Mac. BRIDGE sta nel tuo spazio cloud e viene creata solo dopo un altro tuo sì |
| Q7 | I tuoi Mac (nome = utente macOS) | questo Mac | li usano `/relink` e `/check`. Il nome utente spesso è il tuo nome vero |
| Q8 | Dove si trova adesso la cartella del kit | — | il posto in cui l'hai spostata, se l'hai spostata |
| Q9–Q11 | Chat principale (l'"hub"), il suo file di note, la chat per le domande libere | questa chat | revisione settimanale e `/sitrep all` |
| Q12 | Canali da creare; quali sono privati | un canale | **I nomi diventano nomi di cartelle: mai il nome di un cliente, usa un codice, per esempio C01.** Il kit non copia mai quelli privati nel cloud (iCloud può farlo, se sincronizza i tuoi Documenti) |
| Q13 | Una cartella cloud condivisa con le persone della Q2 | nessuna | scambiare file con loro |
| Q14 | Installare il watcher | più tardi (Uso quotidiano: no) | incolli tu una riga; insieme ricevi quella per toglierlo |
| Q15–Q16 | Lingua delle regole; dove tenere le regole base | lingua di questa chat; le istruzioni dell'app, per ogni chat | le incolli tu. Già fatto nell'Avvio rapido? Salta |

## Vi siete capiti?
Prima del primo lavoro vero, incolla questa richiesta (nessun passo la avvia per te):
```
In cinque righe brevi, dimmi che cosa hai capito: in che cosa voglio aiuto per prima cosa; come
preferisco che tu mi chieda le cose; quanto puoi fare senza chiedere, ambito per ambito; che cosa
non farai mai; che cosa non sai ancora o non puoi fare su questo Mac. Non fare altro.
```
**Correggi ogni riga sbagliata.** Se non hai scritto altro, "senza chiedere" è il livello L1: chiede prima ([regole](../rules/CLAUDE_RULES.it.md), sezione 6). Ripeti la domanda una volta al mese.
