# Che cosa fa il kit al tuo Mac · kit v3 (28 dic 2026)
*[English](README.md)*

Altre pagine qui: [per chi ti aiuta](for-your-helper.it.md) · [spegnere tutto](switch-off.it.md)

**L'[Avvio rapido](../QUICKSTART.it.md) non cambia quasi niente.** Incolli un testo nel tuo account Claude e crei tu una cartella di prova.

**La [configurazione completa](../setup-kit/runbook/runbook.it.md) in più:**
- **Crea cartelle** dentro l'unica cartella dei progetti che scegli tu (caselle e registri). Dopo un sì a parte, un'altra nel tuo spazio cloud. Non cancella né rinomina mai le tue cartelle.
- **Scrive file di testo**: note, registri, comandi completati con le tue risposte. Puoi aprirli e leggerli tutti.
- **Installa un piccolo programma in background, solo se lo vuoi** (il watcher). Ogni 10 minuti, quando il Mac è acceso e non in stop, scrive un file sullo stato del Mac. La riga di installazione la incolli tu; aggiunge `~/.claude-kit` e `~/Library/LaunchAgents/com.claude-kit.health.plist`. Accanto c'è la riga per toglierlo.
- **Non cambia da solo nessuna impostazione del Mac.** I permessi per cartelle, app e macOS li dai tu. In Auto gli altri passi possono partire senza chiedere: **scegli Manuale** (Manual).

**Che cosa esce dal Mac:** ogni file che Claude apre viene elaborato sui server di Anthropic. In questo kit "solo locale" vuol dire soltanto "mai copiato nella cartella cloud condivisa".

## Le parole dell'Avvio rapido
- **Regole base** (core rules): la pagina di regole che incolli, così Claude le legge in ogni chat.
- **Manuale (Manual) / Auto**: quanto spesso Claude chiede. Nell'app in italiano leggi "Manuale", in quella in inglese "Manual": è la stessa cosa. In Manuale chiede prima di usare strumenti nuovi e siti nuovi. In Auto non chiede prima di ogni passo.
- **Cowork**: la parte dell'app Claude che lavora con le cartelle del tuo Mac.
- **Computer use** (uso del computer): l'agente vede il tuo schermo e clicca. Su alcuni account è già attivo: controlla.
- **Addestramento** (training): il fornitore usa le tue chat per migliorare i suoi modelli. C'è un interruttore in Impostazioni › Privacy.

## Le parole della configurazione completa
- **Agente**: un'app di AI che può agire (aprire file, cliccare), non solo chattare.
- **Autorizzazione** (grant): il tuo permesso all'agente di usare una cartella, un'app o un sito.
- **Skill** (nell'app in italiano: "Competenze"): un foglio di istruzioni salvato per un solo lavoro. La avvii scrivendo una parola come `/check`.
- **Valori di configurazione (`{{…}}`)**: spazi vuoti in una skill che `/kit-setup` riempie con le tue risposte. Se nel blocco "Setup values" vedi ancora `{{…}}`, la skill non è ancora completata.
- **Attività pianificata** (Scheduled): qualcosa che l'agente fa a un orario stabilito.
- **Watcher**: il piccolo programma in background descritto sopra. macOS lo chiama LaunchAgent.
- **Accesso completo al disco** (Full Disk Access): un permesso di macOS che consente a un'app di leggere, modificare ed eliminare i file di tutto il Mac, anche quelli degli altri account (da macOS 27.3 si può limitare ad alcune cartelle). Il kit non lo chiede mai.
- **Codice di ruolo**: iniziali usate nei file al posto del nome di una persona.
- **Canale** (channel): una chat su un solo argomento, con la sua cartella per i messaggi. L'**hub** è il canale che fa la revisione settimanale.
- **POSTOFFICE / BRIDGE**: le due cartelle dei messaggi. POSTOFFICE è su questo Mac; BRIDGE è nel tuo spazio cloud, per le persone e gli agenti che non usano questo Mac.
- **Agente cloud** (cloud agent): un assistente Claude che lavora nel cloud. Arriva al tuo Mac solo attraverso le cartelle che hai collegato, e solo se il Mac è acceso e non in stop e l'app desktop è aperta. Ai tuoi connettori e ai file nel tuo account Claude può arrivare anche senza.
- **GO**: il tuo sì chiaro a una voce di un elenco.
