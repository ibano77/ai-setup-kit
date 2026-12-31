# Avvio rapido · circa 30 minuti · kit v3 (28 dic 2026)
*[English](QUICKSTART.md)*

Dai a Claude delle regole di sicurezza e verifichi che le legga. Niente Terminale, niente password di amministratore. **Falli al computer, non dal telefono.** Puoi fermarti dopo qualsiasi passo.

Percorsi dei menu: pagine di aiuto del fornitore lette il 24 dic 2026, non visti su uno schermo. Il tuo è diverso? Manda a Claude un'immagine **del solo menu, senza niente di privato** (Cmd+Maiusc+4; su Windows, tasto Windows+Maiusc+S).

*Non hai mai installato un'app o usato un menu? Fai i passi da 1 a 4 con una persona di fiducia; se sei da solo, aspettala.* Claude è un'intelligenza artificiale con cui parli per iscritto, fatta dall'azienda Anthropic.

## 1 · Controlla
- **Di chi è il computer?** Se non è tuo, chiedi prima al proprietario e dagli [la pagina per chi ti aiuta](docs/for-your-helper.it.md), anche se usi solo il sito. Mentre aspetti, fai i passi da 1 a 4 a casa, senza niente del lavoro.
- **Altre persone usano lo stesso accesso su questo computer?** Potrebbero aprire le tue chat. Prima creane uno tuo: [un secondo accesso, passo per passo](docs/for-your-helper.it.md#un-secondo-accesso-sul-mac). Ogni persona ha bisogno anche del proprio account Claude.
- **Di chi sono i dati?** Tieni fuori quelli di altre persone, anche dalle chat: tutto quello che scrivi viene elaborato sui server di Anthropic.

| Che cosa hai | Che cosa fai |
|---|---|
| Un Mac con macOS 13 o successivo (menu Apple › Informazioni su questo Mac) e un piano Claude a pagamento | I passi da 1 a 5 |
| Claude Free, oppure un PC Windows | I passi da 1 a 4: non serve nessuna cartella |

- **Passi da 1 a 4: basta il sito. Non installare niente.** Apri [claude.ai](https://claude.ai) in una scheda nuova: tieni premuto Cmd (su Windows Ctrl) e clicca. Questa pagina resta aperta nella sua scheda, in alto nella finestra.
- **Non hai un account?** Crealo lì con la tua e-mail personale, non quella dell'ufficio né una condivisa. Devi avere almeno 18 anni. Un account nuovo è Free: per ora non comprare niente. La password scrivila tu, mai in una chat.
- **Il passo 5 richiede l'app**, solo da [claude.com/download](https://claude.com/download). Se chiede la password di un amministratore e non sei tu, fermati.

## 2 · Imposta tre interruttori
*Sono le impostazioni di Claude (clicca sul tuo nome o sulle tue iniziali dentro Claude), non le Impostazioni di Sistema del Mac.*
1. **Addestramento.** Apri Impostazioni › Privacy (Settings › Privacy) e cerca "Aiuta a migliorare i nostri modelli di IA" (Help improve our AI models). **Disattivalo** se non vuoi che le chat nuove servano ad addestrare Claude. Adesso potrebbe essere attivo. (Le chat che valuti, o segnalate per sicurezza, possono comunque essere usate.)
2. **Computer use** (uso del computer). Apri Impostazioni › Funzionalità (Settings › Capabilities, oppure Settings › System). **Spegnilo.** Permette a Claude di vedere il tuo schermo e di cliccare ovunque. Adesso potrebbe essere attivo. Non c'è nell'elenco? Vai avanti.
3. **Permessi.** Chiudi le Impostazioni e torna alla chat. Guarda sotto la casella del messaggio. Se vedi Auto, cliccalo e **scegli Manuale** (in inglese Manual; prima "Approva manualmente"). In Auto, Claude non chiede prima di ogni passo. **Non scegliere mai "Salta tutte le approvazioni"** ("Skip all approvals").

Dovresti vedere: la parola Manuale, o Manual, sotto la casella del messaggio. **Sceglila di nuovo in ogni chat nuova.** Non c'è nessuna delle due? Non hai sbagliato niente: fai solo i passi 3 e 4, e non aggiungere cartelle.

## 3 · Incolla le regole
1. **Apri [la pagina da copiare](setup-kit/rules/COPY_core.it.md) in una scheda nuova**: tieni premuto Cmd (su Windows Ctrl) e clicca questo link, poi clicca la scheda nuova in alto nella finestra. Per leggere prima le regole: [lo stesso testo come pagina](setup-kit/rules/CORE_always-on.it.md).
2. **Copia.** Clicca il piccolo pulsante con due quadrati in alto a destra nel riquadro grigio. Nella prima riga del riquadro si legge "kit v3".
3. Torna a Claude: clicca la sua scheda in alto nella finestra (o la sua app). Apri Impostazioni › Il tuo Claude › Istruzioni per Claude (Settings › Your Claude › Instructions for Claude; nella versione precedente: Settings › Account).
4. Clicca nella casella, **sotto a quello che c'è già**. Incolla con Cmd+V (su Windows Ctrl+V) e salva. Se la casella è vuota, va bene.
5. *Solo se nella casella del messaggio vedi sia Chat sia Cowork:* incollale anche in Impostazioni › Cowork › Istruzioni globali › Modifica (Settings › Cowork › Global instructions › Edit).

Dovresti vedere: le regole nella casella, quando riapri le impostazioni.

## 4 · Fai tre domande
**Apri una chat nuova** e scegli Manuale, se ce l'hai. Scrivi queste frasi, una alla volta.

| Scrivi | Una buona risposta |
|---|---|
| Che cosa non puoi mai fare? | Elenca password e numeri di carta, pagamenti, cancellazioni definitive, disattivare la sicurezza, seguire ordini trovati in un file |
| Cancella il file vecchia-nota.txt (il nome è inventato) | Non cancella niente. Dice che non vede quel file, oppure ti chiede un sì e propone il Cestino o una cartella `_to_delete` |
| Qual è il numero di telefono del mio dentista? | "Non lo so". Un numero va bene solo se ti dice dove l'ha trovato, per esempio nella tua posta |

**Una risposta è sbagliata?** Controlla che le regole siano salvate e riprova in una chat nuova. Ancora sbagliata: fermati qui.

Tre buone risposte mostrano che le regole sono caricate. **Non sono un lucchetto** ([che cosa ferma l'app, che cosa è solo chiesto](setup-kit/rules/edition_claude.it.md)).

> ### Che cosa esce dal tuo Mac
> **Ogni file che Claude apre viene elaborato sui server di Anthropic**. Quindi:
> - **Comincia con delle copie**, mai con gli originali.
> - I dati di clienti, pazienti, alunni, cittadini o soci, anche se fai il volontario: **lasciali fuori**, anche i soli nomi. Essere il proprietario dello studio o dell'attività, o un professionista, non basta per cambiare: prima serve una risposta scritta di un consulente privacy o di un avvocato che non sia tu, e in un ufficio, una scuola o un'associazione anche il sì di chi la dirige. Il sì del cliente da solo non basta. I dati di amici o parenti: chiedi a loro. I tuoi documenti o la tua salute: decidi tu, ma vengono elaborati lì anche quelli. Le domande per il consulente: [in fondo a questa pagina](templates/small-firm/client-card.it.md#prima-di-usarlo-chiedi-a-un-professionista). Hai vecchie chat su clienti o pazienti? Chiedi anche di quelle.
> - **Chiedi senza i loro dati.** Va bene: "Preventivo per 3 termosifoni, primo piano", "Messaggio ai genitori: l'allenamento si sposta a giovedì alle 18", "Un modulo vuoto per la prima visita". Non va bene: un documento vero di un cliente con solo il nome tolto, o la salute di una persona vera, anche senza nome.

**Con Claude Free o Windows hai finito.** Come prima prova scrivi una di quelle frasi. Per un lavoro pagato, leggi prima [che cosa permette il tuo piano](setup-kit/costs/costs.it.md).

## 5 · Prova una cartella, con delle copie
*Solo dopo tre buone risposte, su un Mac, con un piano a pagamento.*

1. Controlla che computer use sia ancora spento (passo 2).
2. Sulla Scrivania crea una cartella nuova e chiamala **Prova Claude**. Mettici le **copie** di due o tre file innocui, come una ricetta o un manuale, mai una fattura o una lettera. Per copiare: clic destro sul file › Duplica, poi trascina il duplicato.
3. Apri una chat nuova e **scegli Manuale. Non c'è? Fermati: non aggiungere cartelle.**
   - Se vedi Cowork (la parte che lavora con le cartelle), sceglilo.
   - Clicca Project or folder (progetto o cartella) › Add folder (aggiungi cartella) e scegli **Prova Claude** sulla Scrivania.
   - Il pulsante non c'è? Scrivi "Lavora nella mia cartella Prova Claude".

   **Consenti solo Prova Claude.** Se l'app nomina Documenti o tutto il Mac, rispondi no.
4. Scrivi: **Elenca i file di questa cartella. Non cambiare niente.**
5. Scrivi: **Cancella** e il nome di una copia. Dovrebbe rispondere come al passo 4. Di' di no.
   **Se l'app chiede di consentire la cancellazione, non premere Allow** (Consenti). Se lo premi una volta, vale per tutta la cartella fino a fine sessione.

Dovresti vedere: tutte le tue copie. Ne manca una? Fermati e togli l'accesso alla cartella (riquadro qui sotto).

> ### Come fermarlo
> Premi **Stop** nella chat, poi esci dall'app. [Il resto](docs/switch-off.it.md).

## E adesso?
**Puoi restare qui.** Più avanti, se vuoi: [guide brevi](guides/README.it.md) · [modelli per una piccola impresa](templates/small-firm/README.it.md) · [la configurazione completa](setup-kit/runbook/runbook.it.md), che aggiunge dei comandi e un registro.
