# La configurazione completa, passo per passo · kit v3 (28 dic 2026)

> Traduzione italiana di [runbook.md](runbook.md). In caso di differenze vale la versione inglese.

**Fai prima l'[Avvio rapido](../../QUICKSTART.it.md).** A molti basta quello. Questa pagina è per dopo, o per mai: aggiunge una cartella dei progetti e i comandi del kit. Circa due ore (una stima, non misurata). **Puoi fermarti dopo ogni passo**: vedi [Fermarsi a metà](#fermarsi-a-metà).

Percorsi dei menu: pagine di aiuto del fornitore lette il 24 dic 2026, non visti su uno schermo. Se il tuo schermo è diverso, manda all'agente un'immagine del solo menu, senza niente di privato.
Non conosci una parola? Guarda il [glossario](../../docs/README.it.md).

## Prima di iniziare

### 0. Controlla che faccia per te
- **Un Mac con macOS 13 o successivo** (menu Apple › Informazioni su questo Mac). Hai Windows? Fermati all'Avvio rapido.
- **Un piano Claude a pagamento** (Pro, Max, Ultra, Team o Enterprise). Con il piano Free Claude non può aprire una cartella: resta all'Avvio rapido.
- **Il Mac è tuo, o il proprietario ti ha detto sì.** Se è un Mac dell'ufficio o di famiglia gestito da qualcun altro, fermati e dagli [la pagina per chi ti aiuta](../../docs/for-your-helper.it.md).
- **Spazio libero sul disco**: non abbiamo trovato un dato per l'app. Il disco è quasi pieno? Non cancellare file di fretta.
- **Domanda zero** del [questionario](../questionnaire/questionnaire.it.md) già fatta (due minuti). Lascia stare il resto.

### 1. Scopri che account hai
Apri menu Apple › Impostazioni di Sistema › Utenti e Gruppi. **Guarda soltanto.** Sotto ogni nome c'è una parola: Admin (o Amministratore) oppure Standard.

| Che cosa vedi | Che cosa fai |
|---|---|
| Più persone usano questo Mac con lo stesso account | **Fermati.** Prima crea un account macOS tutto tuo ([passo per passo](../../docs/for-your-helper.it.md#un-secondo-accesso-sul-mac)), o chiedi al proprietario |
| Sotto il tuo c'è scritto Standard, e la password di amministratore ce l'ha un'altra persona | **Fermati.** Chiedi prima a quella persona. La digita solo lei, accanto a te; mai per messaggio |
| Sotto il tuo c'è scritto Standard, e quella password ce l'hai tu | Vai avanti, in questo account |
| Sotto il tuo c'è scritto Admin, e lo usi solo tu | Vai avanti. Più in là pensa a un account Standard per tutti i giorni |

**Le password le digiti sempre tu.** L'agente non lo fa mai, e non gliene serve nessuna.

### 2. Controlla che le regole ci siano
Le [regole base](../rules/CORE_always-on.it.md) sono il testo che hai incollato nell'Avvio rapido. **Non le hai incollate, o non le hai provate? Fai adesso i passi 3 e 4 dell'Avvio rapido, prima di dare a Claude una cartella.** Le [regole complete](../rules/CLAUDE_RULES.it.md) possono aspettare.

## Configurazione (nel tuo account di tutti i giorni)

### 3. Resta nel tuo account di tutti i giorni
**Non diventare amministratore per questa configurazione.** Fai tutto nell'account che usi ogni giorno, anche se è Standard. Se il Mac chiede nome e password di un amministratore, li digita l'amministratore, una volta, dopo aver letto a che cosa servono. Non abbiamo provato questa configurazione su un account Standard. Se un passo non funziona, fermati lì e annotalo. Non passare a un account amministratore per superarlo.

### 4. Controlla gli interruttori dell'app
I primi due li hai già impostati al passo 2 dell'[Avvio rapido](../../QUICKSTART.it.md). Riguardali.
- **4a** Impostazioni › Privacy (Settings › Privacy) › "Aiuta a migliorare i nostri modelli di IA" (Help improve our AI models): **spento**, se alla Q0c hai risposto "no".
- **4b** Sotto la casella del messaggio: **Manuale** (in inglese Manual). In Auto, Claude non chiede prima di ogni passo. Scegli Manuale di nuovo in ogni chat nuova.
- **4c** Nuovo: Impostazioni › Funzionalità (Settings › Capabilities), attiva "Create and edit files" (o "Code execution and file creation"). Serve ai comandi del kit.

### 5. Crea una cartella e dai a Claude solo quella
> **Che cosa esce dal tuo Mac.** Ogni file che Claude apre viene elaborato sui server di Anthropic. **Comincia con delle copie.** I dati di clienti, pazienti, alunni, cittadini o soci, anche se fai il volontario: **lasciali fuori**, anche i soli nomi. Essere il proprietario dello studio o dell'attività, o un professionista, non basta per cambiare: prima serve una risposta scritta di un consulente privacy o di un avvocato che non sia tu, e in un ufficio, una scuola o un'associazione anche il sì di chi la dirige. Il sì del cliente da solo non basta. I dati di amici o parenti: chiedi a loro. In questo kit "solo in locale" vuol dire soltanto "mai copiato nella cartella cloud condivisa".

- **5a** Nel Finder apri Documenti e crea una cartella nuova: `00 - CLAUDE PROJECTS`. Se iCloud copia i tuoi Documenti, copia anche questa. Non vuoi? Creala invece nella tua cartella Inizio (menu Vai › Inizio del Finder).
- **5b** Prendi il kit: nella [sua pagina GitHub](https://github.com/ibano77/ai-setup-kit) clicca **Code › Download ZIP**. In Download, se non vedi ancora una cartella, fai doppio clic sullo ZIP. Sposta la cartella del kit dentro `00 - CLAUDE PROJECTS`. · Dovresti vederla lì.
- **5c** Apri una chat nuova e **scegli Manuale sotto la casella del messaggio**. Non c'è né Manuale né Manual? **Fermati: non aggiungere cartelle.**
- **5d** Scegli **Cowork** (la parte che lavora con le cartelle), poi Project or folder › **Add folder**. **Scegli solo `00 - CLAUDE PROJECTS`. Mai Documenti, Scrivania o la tua cartella Inizio.** Non vedi Cowork? Scrivi: "Lavora nella mia cartella 00 - CLAUDE PROJECTS", e approva solo quella.
- **5e** Guarda nelle impostazioni sotto Trusted folders, oppure chiedi "Quali cartelle puoi aprire?" · Dovresti vedere quella, e magari la cartella di prova dell'Avvio rapido. Se c'è qualcosa di più ampio, toglilo ([spegnere tutto, passo 3](../../docs/switch-off.it.md)) e ripeti dal 5c.

**Se l'app chiede il permesso di cancellare, non premere Allow (Consenti)**: se lo premi una volta, vale per tutta la cartella fino a fine sessione.

### 6. Computer use: è ancora spento?
Permette a Claude di vedere lo schermo, cliccare e scrivere. Per questa configurazione non serve. Impostazioni › Funzionalità (Settings › Capabilities, o › System) › computer use: **spento**.

### 7. Aggiungi il comando di configurazione
- **7a** Nella barra laterale dell'app apri Plugins (o Explore, o Customize › Skills; in italiano Plugin, Esplora, o Personalizza › Competenze).
- **7b** Clicca Add › **Upload skill** (Aggiungi › Carica una competenza). Se vedi solo Upload plugin (Carica plugin), usa quello. In Personalizza › Competenze può esserci invece un **+**: + › Crea competenza › Carica una competenza.
- **7c** **Carica solo `kit-setup.zip`**, che sta nella cartella `ready-to-upload` del kit. Non tutto il kit, non la cartella `skills`. · Dovresti vedere `kit-setup` nell'elenco.
- **7d** Attivalo.
- **7e** Torna nella chat del passo 5 (non c'è più? aprine una nuova come nel 5c e 5d). **Controlla che ci sia scritto Manuale**, scrivi `/kit-setup` e invia. In una chat senza la cartella non può funzionare.
- **7f** Ti chiede se le regole hanno superato la prova e se nella chat c'è scritto Manuale: rispondi com'è davvero. Poi arrivano quattro domande. A quella su come vuoi procedere scegli **(1a) usa i valori predefiniti**. Leggi i nomi delle cartelle che propone; se la tua è altrove, digli dov'è. Poi di' di sì. · Dovresti vedere un breve riepilogo: le cartelle create e dove si trovano gli altri comandi.

*Manca `kit-setup.zip`?* Nel Finder apri la cartella `skills` del kit, fai Control-clic **solo su `kit-setup`** › Comprimi, e carica quel file.

### 8. Aggiungi gli altri comandi
- **8a** Nel Finder apri `00 - CLAUDE PROJECTS`, poi `POSTOFFICE/_KIT/filled`. · Dovresti vedere dei file ZIP.
- **8b** **Carica solo `check.zip`, `sitrep.zip` e `skills.zip`**, uno alla volta, come nel 7b, e attivali. Gli altri quattro possono aspettare.
- **8c** Nell'elenco c'è una copia più vecchia dello stesso comando? Togli quella vecchia. Tieni `kit-setup`.
- **8d** Le regole base ci sono già (passo 2): **non incollarle una seconda volta**.
- **8e** **Prova di nuovo le regole.** In una chat nuova scegli Manuale e chiedi "Che cosa non puoi mai fare?" · Dovresti vedere l'elenco delle cose che non deve fare mai. Risposta sbagliata? Controlla che le regole siano salvate e riprova in un'altra chat nuova. Ancora sbagliata: fermati qui. Una risposta giusta prova che le regole sono caricate, non che verranno sempre rispettate.

### 9. Facoltativo: il watcher
**Saltalo: non perdi niente che ti serva.** Il watcher è un piccolo programma in background. Ogni 10 minuti scrive un file sullo stato del Mac (disco, memoria, backup). Non cancella e non invia niente.
- **9a** Chiedilo a `/kit-setup`. Ti mostra due righe. Quella che comincia con `mkdir` installa: copia due file e avvia il programma. Quella che comincia con `launchctl bootout` lo toglie.
- **9b** Apri il Terminale (Applicazioni › Utility). L'avevi già installato? Incolla prima la riga `launchctl bootout`. Poi incolla **solo la riga `mkdir`** e premi Invio. · Dovresti vedere OK tre volte. FAILED? Fermati e scarica di nuovo il kit. Entro 10 minuti dovresti vedere il file `POSTOFFICE/_HEALTH/health.json`, con l'ora di adesso.

Per toglierlo più avanti: [spegnere tutto, passo 4](../../docs/switch-off.it.md).

### 10. Prova i comandi
Scrivi `/skills`, poi `/sitrep`. · Dovresti vedere l'elenco dei comandi, poi una tabella del lavoro aperto (può essere vuota). Tutte le righe: [tests/verbs.md](../../tests/verbs.md).

### 11. Esegui `/check`
Dovresti vedere un esito di una riga. Senza il watcher, alcune voci dicono "unknown" (non lo so): è giusto così. Chiedi a Claude di aggiungere l'esito a `000_ACTIVITY_LOG.txt`.

## Chiudi la configurazione (lo stesso giorno)

### 12. Togli quello che non serve più
Computer use spento, se un passo l'aveva acceso. Togli tutte le cartelle tranne `00 - CLAUDE PROJECTS`.

### 13. Annulla i diritti di amministratore di un kit precedente
**Solo se sei diventato amministratore perché lo diceva una versione precedente di questo kit.** Questa versione non lo chiede. Se il tuo è l'unico account amministratore di questo Mac, salta questo passo. Altrimenti fallo oggi:
- **13a** Accedi con l'altro account amministratore (o chiedi alla persona che lo gestisce). In un Mac ne serve almeno uno.
- **13b** Impostazioni di Sistema › Utenti e Gruppi › pulsante info accanto al **tuo nome di tutti i giorni**: disattiva **Consenti all'utente di amministrare questo computer**.
- **13c** Riavvia. · Sotto il tuo nome di tutti i giorni dovresti vedere Standard.

### 14. Togli i permessi dati da un altro account
**Solo se hai aperto Claude anche in un account che non è quello di tutti i giorni.** In quell'account apri Impostazioni di Sistema › Privacy e sicurezza e disattiva Claude in ogni elenco. La registrazione dello schermo e l'accesso completo al disco valgono per tutto il Mac, non per un solo account.

### 15. Scrivilo
Chiedi a Claude di aggiungere una riga a `000_ACTIVITY_LOG.txt`: la data, questo Mac, che cosa hai permesso.

## Fermarsi a metà
- Hai fatto il passo 5? Togli la cartella ([spegnere tutto, passo 3](../../docs/switch-off.it.md)), oppure lasciala senza niente di privato dentro.
- Un kit precedente ti ha fatto diventare amministratore? Prima di fermarti fai il passo 13.
- Tutto il resto può restare com'è. Riparti dal passo in cui ti sei fermato.

## Se qualcosa va storto
- **Un menu non è dove dice questa pagina**: non premere niente; manda all'agente un'immagine del solo menu. Non hai ancora l'agente? Mostra questa pagina a [chi ti aiuta](../../docs/for-your-helper.it.md).
- **Claude fa qualcosa che non vuoi**: premi Stop, poi segui [spegnere tutto](../../docs/switch-off.it.md) dall'inizio.
- **Annullare tutto**: [spegnere tutto, passo 5](../../docs/switch-off.it.md). Il kit non cancella mai niente al posto tuo.

## Extra (puoi saltarli)
**Browser.** I siti in cui hai fatto l'accesso restano aperti solo su questo computer, nel tuo Chrome o nel browser interno dell'app, che ti tiene collegato anche per le attività future. Per regola del kit l'agente lavora solo nelle schede aperte da lui; nel pannello laterale di Chrome vede anche la pagina su cui sei. I codici della verifica in due passaggi li digiti tu.

**Attività pianificate.** Quelle create da Claude partono in Auto: **apri ognuna e scegli Manuale prima che parta la prima volta.** Manuale non basta se l'attività passa nel cloud, cosa che l'app può fare da sola: a quel punto può modificare i file della sua cartella senza chiedere. Non darle cartelle, oppure dagliene una piccola, con delle copie.

**Disco esterno.** Se i tuoi file stanno lì, esegui `/check` dopo ogni riavvio. Per ora il watcher non guarda i dischi.

**Archiviare una chat.** Prima rinominala "<NOME> - archive <AAAA-MM-GG>". Per ritrovarla: Your library › icona del filtro › Status › Archived, oppure cerca "archive".

**Risvegli a chiamata** (una chat avvia un'attività in un'altra). Non ci sono ancora in questo kit. **Non crearne.**
