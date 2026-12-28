# Spegnere tutto · kit v3 (28 dic 2026)
*[English](switch-off.md)*

**ADESSO:**
1. **Premi Esc**: così Claude smette di muovere il tuo mouse.
2. **Premi Stop nella chat, poi Cmd+Q.**
3. Claude lavora anche in Chrome? Clicca su Chrome e **premi Cmd+Q anche lì**: l'estensione continua anche ad app chiusa.

L'app non risponde? Premi Opzione+Cmd+Esc, scegli Claude, clicca Uscita forzata.

**POI: ferma quello che gira senza il tuo Mac.** Uscire dall'app non basta. In un browser:
1. Apri [claude.ai](https://claude.ai) e premi Stop in ogni chat che sta ancora lavorando.
2. Apri [claude.ai/scheduled-task](https://claude.ai/scheduled-task) e metti in pausa tutte le attività. Ce n'è una in corso? Aprila e premi Stop lì.

Fatto? Respira. Il resto può aspettare qualche minuto.

**È già successo qualcosa?**
- Manca un file: guarda nel Cestino, poi nelle cartelle `_to_delete` e `00 ARCHIVE`, poi nel tuo backup. Non svuotare il Cestino.
- Una password o un codice è finito in una chat: cambialo subito, sul sito di quel servizio.
- È partito un messaggio: avvisa chi lo ha ricevuto.

Per aiutarti nessuno ha bisogno della tua password. Non te la senti da solo? Dai questa pagina a [una persona di cui ti fidi](for-your-helper.it.md).

## I cinque passi
Fai solo quelli che vuoi. Prova il passo 1 una volta, in un giorno tranquillo.
Percorsi dei menu: pagine di aiuto del fornitore lette il 24 dic 2026, non visti su uno schermo; i tasti a memoria. Se il tuo schermo è diverso, non premere niente e chiedi a chi ti aiuta.

### 1. Pausa
Fai ADESSO e POI, in cima a questa pagina. Tre cose da sapere:
- Senza Stop il lavoro va avanti: nel cloud anche ad app chiusa, oppure sul Mac quando riapri l'app.
- Le attività mettile in pausa, non eliminarle. Nell'app sono sotto "Pianificate" (Scheduled, nella barra laterale o in Esplora).
- Chiudere la finestra non basta: Cmd+Q.

*Per tornare indietro:* riapri l'app e riprendi le attività.

### 2. Lascia che dia solo consigli
Di' a Claude, **in ogni chat che usi**: "Da adesso, per <ambito>, dai solo consigli: non fare nessuna azione, anche se te la chiedo di passaggio (livello L0)." Perché valga in tutte le chat, scrivi la stessa riga anche nelle tue istruzioni di Claude. Le attività pianificate non lo sanno: mettile in pausa. Per saperne di più: [regole, sezione 6](../setup-kit/rules/CLAUDE_RULES.it.md).

*Per tornare indietro:* rialza il livello; è una modifica alle regole (sezione 5).

### 3. Togligli gli accessi
- **Cartelle**: nelle impostazioni (Settings) cerca Trusted folders e toglile tutte.
- **Posta, calendario, spazio cloud**: apri [i tuoi connettori](https://claude.ai/customize/connectors/yours) (nell'app: Personalizza › Connettori, in inglese Customize › Connectors; oppure Plugin, o Esplora). Apri ognuno di quelli che hai aggiunto e scegli **Disconnect** (disconnetti). Appartengono al tuo account, non a questo Mac, quindi così si ferma anche il lavoro nel cloud.
- **Computer use**: Impostazioni › Funzionalità (Settings › Capabilities, o › System), spegni "Abilita uso del computer".
- **Chrome**: togli l'estensione Claude, se l'hai aggiunta. Funziona anche ad app chiusa.
- **Il Mac**: Impostazioni di Sistema › Privacy e sicurezza. **Disattiva Claude in ogni elenco in cui lo vedi**: Accesso completo al disco, File e cartelle, Accessibilità, Registrazione schermo e audio di sistema, Automazione e, da macOS 27.3, Ignora protezioni di sistema e app.

*Per tornare indietro:* concedi di nuovo ogni accesso.

### 4. Togli il watcher
Solo se l'hai installato (passo 9 della configurazione completa). Questa riga ferma il piccolo programma in background e cancella i file che aveva installato, nient'altro. Apri il Terminale (Applicazioni › Utility), incollala e premi Invio:
```
launchctl bootout gui/$(id -u)/com.claude-kit.health; rm -f ~/Library/LaunchAgents/com.claude-kit.health.plist ~/.claude-kit/health.sh ~/.claude-kit/health.err; rmdir ~/.claude-kit
```
"Directory not empty" e "No such process" sono innocui. Poi apri Impostazioni di Sistema › Privacy e sicurezza › File e cartelle: **se vedi zsh o health.sh, disattivali.** La riga qui sopra non toglie quel permesso.

*Per tornare indietro:* rifai il passo 9.

### 5. Togli tutto
1. Fai i passi 1, 3 e 4. Togliere solo l'app non ferma le attività nel cloud e non scollega niente.
2. **Togli le skill del kit** da dove le hai caricate: Plugin (o Esplora, o Personalizza › Competenze), apri ognuna, poi ··· › Elimina (Delete, o Remove). **Togli le regole che hai incollato**: Impostazioni › Il tuo Claude › Istruzioni (Settings › Your Claude › Instructions), e Settings › Cowork se le hai incollate anche lì. Appartengono tutte e due al tuo account, non a questo Mac.
3. Porta i tuoi file fuori dalla cartella dei progetti. Poi sposta tu quella cartella nel Cestino, e anche la cartella `BRIDGE` nel tuo spazio cloud, se l'hai creata. **La usano anche altri? Avvisali prima**: nel Cestino finiscono anche i loro file.
4. Sposta l'app Claude nel Cestino.
5. Sei diventato amministratore per una versione precedente del kit? Fai il [passo 13](../setup-kit/runbook/runbook.it.md) della configurazione completa.

*Per tornare indietro:* ricomincia dall'[Avvio rapido](../QUICKSTART.it.md).

Il kit non cancella mai niente al posto tuo: i passi che tolgono file li fai tu.

*In caso di differenze vale la versione inglese.*
