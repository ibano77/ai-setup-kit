> Traduzione italiana di [switch-off.md](switch-off.md). In caso di differenze vale la versione inglese.

# Spegnere tutto (v0, 2026-11-26)
Puoi mettere in pausa o togliere l'agente in qualsiasi momento, in pochi minuti, senza aiuto. Prova il passo 1 una volta durante l'installazione, così sai che funziona.

| Passo | Che cosa | Come | Per tornare indietro |
|---|---|---|---|
| 1 | **Pausa** | Nell'app apri Scheduled (Attività programmate; nome del menu non verificato) e metti in pausa ogni attività (pausa, non eliminazione); ferma quelle in corso; poi chiudi l'app. Chiudere l'app non basta: le attività che girano nel cloud continuano, e continuano a usare i tuoi connettori, anche ad app chiusa. | Riprendi le attività; riapri l'app. |
| 2 | **Torna a consigliere (L0)** | Di' all'agente "L0 per <ambito>", oppure cambia il livello nel tuo file di regole locali (`CLAUDE_RULES.it.md`, sezione 6). | Rialza il livello più avanti (è una modifica alle regole, sezione 5). |
| 3 | **Togli gli accessi** | Nelle impostazioni dell'app togli le cartelle concesse e scollega i connettori aggiunti; disattiva l'uso del computer (computer use). I connettori appartengono al tuo account, non a questo Mac: scollegarli ferma anche il lavoro nel cloud. Controlla anche Impostazioni di Sistema › Privacy e sicurezza (Accessibilità, Registrazione schermo; percorso non verificato) e disattiva l'app lì. | Concedili di nuovo. |
| 4 | **Togli il watcher** | Esegui la riga di disinstallazione scritta al passo 9 della guida operativa: `launchctl bootout gui/$(id -u)/com.claude-kit.health; rm -f ~/Library/LaunchAgents/com.claude-kit.health.plist ~/.claude-kit/health.sh ~/.claude-kit/health.err; rmdir ~/.claude-kit`. Un messaggio "Directory not empty" è innocuo. | Reinstalla dal passo 9. |
| 5 | **Togli tutto** | Prima fai i passi 1 e 3: disinstallare l'app non ferma le attività nel cloud né scollega i connettori. Poi disinstalla l'app; sposta tu la cartella dei progetti nel Cestino; togli i diritti di amministratore all'account se li avevi aggiunti. | Ricomincia la guida operativa. |

Il kit non cancella mai nulla al posto tuo: i passi che tolgono file li fai tu.
