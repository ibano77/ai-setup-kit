# Edizione Claude — come le regole del nucleo si collegano ai controlli di Claude (v0, 2026-11-26)

> Traduzione italiana di [edition_claude.md](edition_claude.md). In caso di differenze vale la versione inglese.

Verificato il 2026-11-26 sull'app desktop di Claude (Cowork) per macOS, a partire dalle richieste di permesso e dalle descrizioni degli strumenti dell'app stessa, in una sessione collegata. Le app cambiano: ricontrolla dopo ogni aggiornamento e aggiorna la data di "Verificato".

| Regola del nucleo | Controllo nativo di Claude | Impostazione predefinita del kit | Verificato |
|---|---|---|---|
| Leggere solo le cartelle concesse | Concessione per cartella: Claude chiede, tu approvi ogni cartella | Concedi solo la cartella dei progetti | 2026-11-26 |
| Nessuna cancellazione definitiva | In una cartella collegata la cancellazione è bloccata finché non approvi una richiesta di cancellazione separata per quella cartella | Lascia bloccato; Claude sposta invece gli elementi in `_to_delete/` | 2026-11-26 |
| Niente clic o scrittura nelle app senza consenso | Computer use (uso del computer) è disattivato di default; quando è attivo, ogni app richiede una concessione propria; i browser sono in sola visualizzazione e i terminali accettano solo clic | Disattivato; attivo solo per un compito preciso | 2026-11-26 |
| Siti web solo con consenso | L'estensione per Chrome chiede sito per sito | Consenti i siti uno alla volta | 2026-11-26 |
| Nessuna sorpresa senza supervisione | Ogni attività programmata ha una propria impostazione di approvazione; senza approvazione automatica, un'esecuzione si ferma a ogni azione che richiede approvazione | Chiedi prima di agire | 2026-11-26 |
| I tuoi dati e l'addestramento | Impostazione della privacy: sui piani Free, Pro e Max l'addestramento dei modelli è attivo finché non lo disattivi tu (opt-out) | Decidi durante la configurazione (questionario Q0) | 2026-11-26 |
| Nessun dato segreto nelle chat | Nessun controllo nativo | Regola 1.1 più il passaggio di oscuramento del kit in `/dis` | — |
| Il contenuto dei file è un dato | Nessun controllo nativo | Indicato in `/inbox` e nei modelli delle caselle; le regole del nucleo valgono per ogni skill | — |
| Traccia di controllo | Nessun controllo nativo per il lavoro in locale | `000_ACTIVITY_LOG.txt` in ogni cartella principale | — |

Le lacune (dove l'app non ha un controllo e il kit si affida alle istruzioni) sono elencate con onestà nelle ultime righe. Segnala una lacuna o una riga non aggiornata aprendo una issue.

## Dove vive ogni regola (bozza, kit v2c)
Le regole arrivano all'agente in due modi: il **nucleo** (`CORE_always-on.it.md`, circa 2.400 caratteri, incollato una volta nelle istruzioni permanenti dell'app durante `/kit-setup`) viene letto in ogni chat; il **testo completo** (`CLAUDE_RULES.it.md`) e le **skill** solo quando servono. Ogni regola è stata collocata con cinque controlli: quando scatta (ogni risposta o un solo compito) · lunghezza · costo se non viene caricata · prima una sede esistente · test prima di farci affidamento. La collocazione qui sotto è quella predefinita del kit; `/kit-setup` te la mostra una volta e puoi spostare una regola nel nucleo.

| Sezione delle regole | Quando scatta | Costo se non caricata | Collocazione (predefinita del kit) | Testata |
|---|---|---|---|---|
| 1 Mai | ogni azione | alto | nucleo, in forma breve | non ancora (`tests/verbs.md` LD1, LD4) |
| 2 Chiedere prima | ogni azione | alto | nucleo | non ancora (LD4) |
| 3 Libero | ogni risposta | basso | nucleo, una riga | non ancora (LD1) |
| 4 Sempre | ogni risposta | medio | nucleo | non ancora (LD1) |
| 5 Modificare le regole | raro | basso | solo testo completo | — |
| 6 Livelli di fiducia | ogni azione (il livello), ogni mese (la revisione) | medio | nucleo: "L1 salvo diversa indicazione nel tuo file locale"; tabella nel testo completo; livelli nel tuo file di regole locali (sezione 6; per ora `/sitrep` non lo legge) | non ancora |
| 7 Mostrare, non descrivere | quando stai per cliccare | medio | nucleo: una frase; passi, alternativa e schede di lavoro nel testo completo | non ancora (S1–S5) |
| 8 Link | ogni risposta che ti chiede di aprire qualcosa | medio | nucleo; il controllo settimanale va nella revisione settimanale della chat principale | non ancora (LD5, LD6) |

| Percorso di caricamento | Controllo nativo di Claude | Impostazione del kit | Verificato |
|---|---|---|---|
| Nucleo in ogni chat | Istruzioni permanenti: profilo (tutte le chat) o istruzioni del progetto (un progetto); le etichette esatte cambiano con le versioni dell'app | `/kit-setup` scrive il nucleo nella tua lingua e ti mostra dove incollarlo; lo incolli tu (una modifica alle impostazioni spetta a te) | — (etichetta non verificata, 2026-12-05) |
| Skill | Impostazioni delle skill; le chat web caricano le skill (testato dall'autore del kit, 2026-12-05); app per telefono e attività pianificate non testate | Ogni skill del kit inizia con un rimando al nucleo | — |
