# Guida operativa — configurare un agente AI sul Mac (v0, 2026-11-26, edizione Claude)

> Traduzione italiana di [runbook.md](runbook.md). In caso di differenze vale la versione inglese.

Per un Mac e una persona. Per ogni passo: cosa fai · cosa dovresti vedere. Se un passo non riesce, fermati e vai a Tornare indietro.

## Prima di iniziare
0. **Controlla cosa ti serve** (app, piano, skill attive): il riquadro "Ti serve" nel [README](../../README.it.md). Rispondi ora alla domanda zero del [questionario](../questionnaire/questionnaire.it.md); finché `/kit-setup` non chiede il resto, usa i valori predefiniti indicati lì.
1. Tempo: circa due ore. Tieni a portata di mano la password di amministratore del Mac e i dati di accesso all'account AI (li digiti tu; l'agente mai).
   *C'è un solo account su questo Mac ed è già amministratore?* Salta i passi 3, 13 e 14; valuta di creare più avanti un account Standard per l'uso quotidiano.
2. Leggi `setup-kit/rules/CLAUDE_RULES.md` (una pagina; in italiano: `CLAUDE_RULES.it.md`). Sono le regole che l'agente seguirà. `/kit-setup` le trasforma in un breve "nucleo" da incollare nell'app, così valgono in ogni chat (passo 8).

## Configurazione (con l'utente macOS di tutti i giorni)
3. **Promuovi solo per la configurazione.** In System Settings › Users & Groups (Impostazioni di Sistema › Utenti e gruppi; percorso non verificato) rendi amministratore il tuo utente di tutti i giorni (Standard), poi esci dall'account e accedi di nuovo. Perché: i permessi delle app e le concessioni delle cartelle valgono per singolo account macOS; configurare da un account amministratore separato li mette nel posto sbagliato. · Sotto il tuo nome vedi "Admin" (Amministratore).
4. **Installa prima l'app AI**, dal sito ufficiale del fornitore, accedi e imposta la preferenza sull'addestramento scelta in Q0c (Claude: Settings › Privacy (Impostazioni › Privacy), non verificato). · L'app si apre su una nuova chat.
5. **Crea la cartella dei progetti** (`~/Documents/00 - CLAUDE PROJECTS` o quella scelta in Q5) e concedi all'agente solo quella cartella.
6. **Attiva computer use (uso del computer) solo se ti serve** per questa configurazione, e concedi solo le app che un passo richiede.
7. **Installa il pacchetto di skill**: decomprimi il kit; comprimi la cartella `skills/kit-setup` in uno ZIP (Finder: clic destro › Comprimi, non verificato) e caricalo nell'app in Customize › Skills › + › Create skill › Upload a skill (percorso dalla pagina di aiuto di Anthropic, letta il 15 dic 2026, non verificato a schermo); poi apri una chat nella cartella dei progetti e scrivi `/kit-setup`. Rispondi alle domande. · Ti indica le cartelle create e dove si trovano le skill compilate.
8. **Carica le sette skill compilate** nello stesso modo: `/kit-setup` le lascia come ZIP pronti in `POSTOFFICE/_KIT/filled/<nome>.zip` (il kit non può installare le skill da solo). Se prima hai caricato una skill del kit non compilata, toglila, così restano solo le copie compilate. Poi **incolla le regole base** dove `/kit-setup` ti indica, in una sola lingua (bozza, kit v2c). · In una chat nuova, "Cosa non puoi mai fare?" elenca le regole del "Mai".
9. **Watcher facoltativo** (Q14 = sì): incolla nel Terminale l'unica riga che ti mostra `/kit-setup`. Per disinstallarlo più avanti incolla `launchctl bootout gui/$(id -u)/com.claude-kit.health; rm -f ~/Library/LaunchAgents/com.claude-kit.health.plist ~/.claude-kit/health.sh ~/.claude-kit/health.err; rmdir ~/.claude-kit` (`rmdir` lascia `~/.claude-kit` al suo posto se ci tieni altri file; un messaggio "Directory not empty" è innocuo). · Entro 10 minuti compare `_HEALTH/health.json`.
10. **Prova rapida**: esegui le dieci righe di `tests/verbs.md`. · Ogni riga risponde come descritto.
11. **Esegui `/check`** e conserva l'esito di una riga nel registro attività.

*Browser e dischi esterni.* Se l'agente usa un browser, gli accessi restano sul singolo computer, nel tuo browser; l'agente lavora solo nelle schede che ha aperto lui e non agisce mai sulle tue (per i codici della verifica in due passaggi passi tu a quella scheda e clicchi). Se modelli o dati stanno su un disco esterno, guarda `/check` dopo ogni riavvio (per ora il watcher non controlla i volumi).

## Chiudere la configurazione (lo stesso giorno)
12. **Togli i permessi in più**: disattiva di nuovo computer use se non lo usi ogni giorno; togli le concessioni di cartelle che non ti servono più.
13. **Retrocedi**: riporta il tuo utente di tutti i giorni a Standard; esci dall'account e accedi di nuovo. · Sotto il tuo nome vedi "Standard".
14. **Revoca le concessioni fatte da qualsiasi account amministratore** durante la configurazione (System Settings › Privacy & Security (Impostazioni di Sistema › Privacy e sicurezza), non verificato), così niente resta più ampio del necessario.
15. **Registra** la data, il Mac e cosa hai concesso in `000_ACTIVITY_LOG.txt`.

## Facoltativo: risvegli a chiamata
Per chi tiene un Mac sempre acceso e più chat che si passano lavoro. Altrimenti saltalo. Contesto e lezioni: `posts/post_04_relay-doorbell_v1b.md`.
Lo script di guardia e il prompt non fanno ancora parte del kit; senza, non creare risvegli.
1. Crea l'attività di risveglio da una chat che gira sul Mac dove deve girare (un'attività creata altrove può risultare non collegata).
2. Lascia vuoto l'orario: l'attività parte solo quando un'altra sessione la chiama (osservato in una configurazione il 26 nov 2026; non è una garanzia documentata).
3. Attiva "Require this computer" (etichetta vista il 26 nov 2026) e collega solo la cartella dei progetti.
4. Togli ogni connettore che non serve e controlla l'impostazione di approvazione dell'attività; non dare per scontato che chieda prima. Un risveglio che agisce senza chiedere è una routine fidata L2 (regole, sezione 6): scritta da te, con una data di fine.
5. Incolla il prompt da un file con versione, il cui primo passo è un comando letterale che avvia lo script di guardia (mai una sua descrizione).
6. Chiamala una volta e cerca una ricevuta nella casella di chi ha scritto. Nessuna ricevuta = non funziona.
Regole: solo una chat in cui stai scrivendo tu può avviare uno scambio; i limiti (passaggi, budget giornaliero, stop se nulla cambia, un file di pausa) li tiene lo script di guardia, non il prompt.

## Archiviare le chat
Prima di archiviare una chat, rinominala "<CANALE> - archive <AAAA-MM-GG>", così una ricerca di "archive" la ritrova; non esiste un elenco delle chat archiviate (si trovano solo cercandole; osservato il 7 dic 2026).

## Tornare indietro
Versione completa, passo per passo: `docs/switch-off.it.md`.
- L'agente si comporta male: metti in pausa le sue attività programmate, poi chiudi l'app; togli la concessione della sua cartella; disattiva computer use.
- Watcher: esegui la riga di disinstallazione del passo 9.
- Annullare tutto: elimina tu stesso la cartella dei progetti (Cestino), disinstalla l'app, retrocedi l'utente. Il kit non cancella mai niente al posto tuo.
