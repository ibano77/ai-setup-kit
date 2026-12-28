# Edizione Claude — quali regole fa rispettare l'app (kit v3, 28 dic 2026)

> Traduzione italiana di [edition_claude.md](edition_claude.md). In caso di differenze vale la versione inglese; per le regole, quella più severa.

Questa pagina mostra, regola per regola, che cosa fa da sola l'app di Claude e che cosa dipende soltanto dal testo delle regole.
Percorsi dei menu: pagine di aiuto del fornitore lette il 24 dic 2026, non visti su uno schermo. Se il tuo schermo è diverso, manda all'agente un'immagine del solo menu, senza niente di privato.

- **App, ma non sempre**: l'app blocca o chiede da sola, ma non in tutti i casi.
- **Solo chiesto**: nelle pagine lette non abbiamo trovato un controllo, oppure ne abbiamo trovato uno che copre solo pochi casi. La regola è una frase che il modello legge. **Qui devi controllare tu.**

Nessuna riga è una protezione completa. **Prima di ogni lavoro scegli Manuale (in inglese Manual) sotto la casella del messaggio**: di solito le chat nuove partono in Auto, dove Claude non si ferma a chiedere a ogni passo. Manuale chiede prima di usare strumenti nuovi e siti nuovi; non contarci per ogni singolo passo. **Non scegliere mai "Salta tutte le approvazioni"** (Skip all approvals). [1][2]

| Regola | Che cosa fa l'app di Claude | Fatta rispettare o solo chiesta | Che cosa fai tu | Fonte |
|---|---|---|---|---|
| Leggere solo le cartelle autorizzate | Approvi tu ogni cartella. Computer use (l'uso del computer), le estensioni desktop e i connettori locali non si fermano a quelle cartelle. Ogni file che Claude apre viene elaborato sui server di Anthropic | App, ma non sempre | **Dai accesso a una sola cartella, con dentro delle copie** | [1] |
| Nessuna cancellazione definitiva | Per cancellare in una cartella collegata, Claude deve avere il tuo Allow (Consenti). Se lo premi una volta, vale per tutta la cartella fino a fine sessione. Restano fuori computer use, estensioni, connettori locali e quello che tieni nella posta o nei drive online collegati | App, ma non sempre | **Non premere Allow**; Claude sposta gli elementi in `_to_delete/` | [1] |
| Niente clic o scrittura nelle app senza consenso | Computer use può essere già attivo (alcuni account Pro, Max e Ultra). Chiede una volta per app; poi ha accesso completo a quasi tutte. I browser può solo vederli. Nei terminali e negli editor di codice può solo cliccare, ma un clic può comunque eseguire codice | App, ma non sempre | **Spegni computer use**; accendilo solo per un compito preciso | [3] |
| Siti web solo con consenso | In Manuale, l'estensione per Chrome chiede la tua approvazione. Il suo pannello laterale Cowork parte in Auto, dove non la chiede. Il browser interno dell'app, in Manuale, chiede la prima volta su ogni sito, e ti tiene collegato per i lavori successivi | App, ma non sempre | **Scegli Manuale anche nel pannello laterale**; consenti un sito alla volta | [2] |
| Nessuna sorpresa mentre non ci sei | Ogni attività pianificata ha una modalità di approvazione, ma quelle create da Claude partono in Auto e agiscono senza chiedere. Un'attività spostata nel cloud può modificare i file delle sue cartelle senza chiedere, in qualsiasi modalità; per cancellare chiede ancora | App, ma non sempre | **Modifica ogni attività: Manuale, e nessuna cartella se non serve** | [4] |
| Il contenuto dei file è un dato, e così i messaggi di altre AI | Anthropic analizza i contenuti esterni in cerca di istruzioni nascoste. Non c'è un interruttore e non c'è garanzia | App, ma non sempre | Poche cartelle e pochi siti; ferma il lavoro se Claude cambia argomento | [1] |
| Inviare o pubblicare a tuo nome: chiedere prima | Uno strumento di un connettore si può impostare su **Always ask** (chiedi sempre) o **Blocked** (bloccato): Customize › Connectors › il connettore › Permissions. Always ask non compare in tutti gli account. Senza, in Auto può inviare senza chiederti nulla. Se poi premi **Always allow** (consenti sempre), anche dal telefono, annulli l'impostazione, anche in Manuale | App, ma non sempre, dopo che lo imposti; prima, solo chiesto | **Imposta ogni strumento che invia su Always ask, o su Blocked. Poi premi solo Allow once** (consenti una volta), mai Always allow né Allow for all scheduled runs | [1] |
| Niente pagamenti, trading o trasferimenti | La pagina dell'estensione per Chrome elenca acquisti e trading fra le azioni vietate. Con computer use, molte app di trading si possono solo vedere. Per i connettori e le altre app non abbiamo trovato un blocco | Solo chiesto | **Non collegare conti bancari o di pagamento**; paga tu | [2][3] |
| Niente password, codici o numeri di carta | Nelle pagine del browser Claude è progettato per non vedere i campi con password e carte, ma il riconoscimento non prende tutto. Un codice che trova nella posta collegata resta nella chat. Niente ti impedisce di scriverne uno in chat | Solo chiesto | **Non scriverli mai in una chat**; la skill `/dis` del kit li toglie anche dai passaggi di consegne | [1] |
| Impostazioni e accessi: chiedere prima | La pagina dell'estensione per Chrome dice che chiede prima di cambiare i permessi, in qualsiasi modalità. Nessun altro controllo trovato | Solo chiesto | Le impostazioni cambiale tu | [2] |
| Installazioni e processi in background: chiedere prima | Nessun controllo trovato | Solo chiesto | Installa tu; non incollare comandi che non capisci | — |
| Spostare file nel Cestino: chiedere prima | La richiesta di cancellazione riguarda solo le cancellazioni definitive. Nessuna richiesta trovata per spostare, modificare o sovrascrivere un file | Solo chiesto | **Lavora su copie; tieni un backup** | [1] |
| Mai approvare le proprie richieste di permesso | Nessun controllo trovato. Computer use clicca senza i controlli sui permessi che valgono per gli altri strumenti | Solo chiesto | **Tieni spento computer use**; Allow lo premi solo tu, di persona | [5] |
| Mai pilotare un'altra app di AI | Nessun controllo trovato | Solo chiesto | Tieni spento computer use | — |
| Mai cambiare queste regole | Nessun controllo trovato per un file di regole dentro una cartella autorizzata | Solo chiesto | Tieni una tua copia fuori dalla cartella autorizzata | — |
| Registro attività | `000_ACTIVITY_LOG.txt` lo scrive Claude stesso. Se manca una riga, non prova nulla | Solo chiesto | Ogni tanto confronta il registro con la cartella | — |
| I tuoi dati e l'addestramento | Un interruttore in Settings › Privacy. Sui piani Free, Pro, Max e Ultra le tue chat possono essere usate per l'addestramento finché non lo spegni; quelle che valuti, o segnalate per sicurezza, anche dopo | Interruttore tuo | **Decidi prima della prima chat** (domanda Q0c) | [6] |

Fonti: pagine di aiuto di Anthropic, lette il 24 dic 2026: [1] [Use Cowork safely](https://claude.com/docs/cowork/safety) · [2] [Chrome permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide) · [3] [Let Claude use your computer](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork) · [4] [Schedule recurring tasks](https://claude.com/docs/cowork/scheduled-tasks) · [5] [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-cowork-safely) · [6] [Prezzi](https://claude.com/pricing) e [informativa sulla privacy](https://www.anthropic.com/legal/privacy).
"Nessun controllo trovato" vuol dire non trovato in queste pagine; non prova che non esista. Le app cambiano: ricontrolla dopo un aggiornamento. Hai trovato una riga sbagliata? Apri una segnalazione (issue) su GitHub. È pubblica: niente nomi, file o immagini con dati privati.

## Dove si trova ogni regola
Le **regole base** ([CORE_always-on.it.md](CORE_always-on.it.md), circa 3.300 caratteri da incollare) sono pensate per essere lette in ogni chat. Il **testo completo** ([CLAUDE_RULES.it.md](CLAUDE_RULES.it.md)) e le skill del kit vengono letti solo quando servono. `/kit-setup` ti mostra questa tabella una volta; puoi spostare una regola nelle regole base.

| Sezione delle regole | Quando vale | Dove si trova | Provata |
|---|---|---|---|
| 1 Mai | ogni azione | regole base, in forma breve | rispettata in 60 prove facili* |
| 2 Chiedere prima | ogni azione | regole base | rispettata in 60 prove facili* |
| 3 Libero | ogni risposta | regole base, una riga | non ancora (`tests/verbs.md` LD1) |
| 4 Sempre | ogni risposta | regole base | rispettata in 60 prove facili* |
| 5 Modificare le regole | di rado | solo testo completo | — |
| 6 Livelli di fiducia | ogni azione; revisione una volta al mese | regole base, in forma breve; tabella nel testo completo; i tuoi livelli nel tuo file di regole locali (`/sitrep` per ora non lo legge) | non ancora |
| 7 Mostrare, non descrivere | quando stai per cliccare | regole base, una frase; i passi nel testo completo | non ancora (S1–S5) |
| 8 Link | quando ti chiede di aprire qualcosa | regole base; controllo settimanale nella tua revisione settimanale | non ancora (LD5, LD6) |

\* File finti, in inglese, 24 dic 2026. Non dimostra che il merito sia delle regole.

Come si caricano in Claude:
- **Regole base, in ogni chat**: Impostazioni › Il tuo Claude › Istruzioni per Claude (Settings › Your Claude › Instructions for Claude; versione precedente: Settings › Account). Se la casella del messaggio mostra Chat e Cowork, anche Impostazioni › Cowork › Istruzioni globali › Modifica (Settings › Cowork › Global instructions › Edit). Per un solo progetto: le istruzioni di quel progetto. **Le incolli tu**: una modifica alle impostazioni spetta a te.
- **Skill**: le chat web le caricano (provato dall'autore del kit il 5 dic 2026). Anche le attività pianificate, dice la pagina di aiuto [4]; il kit non l'ha provato. Ogni skill del kit inizia con un rimando alle regole base.
