# Cosa fa il kit al tuo Mac

> Traduzione italiana di [README.md](README.md). In caso di differenze vale la versione inglese.

- **Crea cartelle** dentro l'unica cartella dei progetti che scegli tu (caselle, registri, archivio). Non cancella né rinomina mai le tue cartelle.
- **Scrive file di testo**: note, registri, skill compilate. Testo semplice che puoi aprire e leggere.
- **Se vuoi, installa un piccolo processo in background** (il watcher) che ogni 10 minuti scrive un file sullo stato di salute. La riga di installazione la incolli tu; accanto trovi la riga per disinstallarlo.
- **Non cambia da solo nessuna impostazione di sistema.** Ogni permesso è una richiesta a cui rispondi tu.

## Glossario
- **Agente**: un'app di AI che può agire (aprire file, cliccare), non solo chattare.
- **Concessione** (grant): il tuo permesso all'agente di usare una cartella, un'app o un sito web.
- **Computer use** (uso del computer): l'agente vede il tuo schermo e clicca; è disattivato finché non lo attivi tu.
- **Skill**: un foglio di istruzioni salvato che l'agente segue quando scrivi una parola come `/check`.
- **Attività programmata**: qualcosa che l'agente fa a un orario stabilito.
- **Watcher / LaunchAgent**: un piccolo processo in background di macOS che si avvia a intervalli regolari.
- **Full Disk Access (FDA)** (Accesso completo al disco): un permesso di macOS che consente a un'app di leggere tutto. Il kit non ti chiede mai di darlo a una shell.
- **Codice di ruolo**: iniziali usate nei file al posto dei nomi delle persone.
- **Canale** (channel, anche **lane**): una chat o un progetto per ogni ambito del tuo lavoro, con la sua cartella di posta. L'**hub** è il canale che fa la revisione settimanale; il suo **giro** (sweep) è il controllo periodico della posta di ogni canale.
- **POSTOFFICE / BRIDGE**: le due cartelle di posta del kit: POSTOFFICE su questo Mac, BRIDGE nel tuo spazio cloud per agenti e persone che non vedono questo Mac.
- **Agente cloud** (cloud agent): un assistente Claude che lavora solo nel cloud (per esempio routine programmate) e non vede questo Mac.
- **GO / picker**: un GO è il tuo sì esplicito a una voce di un elenco; un picker è l'insieme di scelte cliccabili che l'agente ti propone.
- **Valori di configurazione (`{{…}}`)**: segnaposto in ogni skill che `/kit-setup` compila con le tue risposte; una skill che mostra ancora `{{…}}` non è compilata.
