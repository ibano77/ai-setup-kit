# Questionario di configurazione (v0, 2026-11-26)

> Traduzione italiana di [questionnaire.md](questionnaire.md). In caso di differenze vale la versione inglese.

Nella v0 la domanda zero si pone a mano (da te o da chi ti aiuta) prima di `/kit-setup`; i giri 1–4 li pone `/kit-setup` come scelte cliccabili, al massimo quattro per giro, con la risposta consigliata per prima. Nessuna domanda chiede una password, un numero di conto, un indirizzo o un importo.

## Domanda zero — a cosa ti serve l'agente?
- Q0a In cosa deve aiutarti per prima cosa? (posta e calendario · documenti e file · una piccola attività · ricerca · programmazione · non lo so ancora)
- Q0b Quanto ti trovi a tuo agio con le impostazioni del computer? (le evito · seguo passi chiari · ho competenze tecniche)
- Q0c Il fornitore può usare le tue chat per addestrare i modelli? (no — disattivalo durante la configurazione · sì · decido dopo)

| Risposta | Cosa cambia |
|---|---|
| Q0b "le evito" | Profilo **Utente di tutti i giorni** (es. un pensionato o un genitore): meno skill possibili, nessun watcher, ogni passo spiegato con parole semplici |
| Q0b "seguo passi chiari" / "ho competenze tecniche" | Profilo **Professionista autonomo** (studente, ingegnere, programmatore, consulente): tutti i comandi, watcher facoltativo |
| Q0a "una piccola attività" | Aggiunge canali per area e una cartella cloud condivisa per una seconda persona |
| Q0c "no" | Il passo 4 della guida operativa disattiva l'addestramento prima della prima chat vera |
| Qualsiasi | La tabella dei costi parte dalla riga più economica che copre Q0a |

## Giri 1–4 (da `skills/kit-setup`)
| # | Domanda | Predefinito | Diventa |
|---|---|---|---|
| Q1 | Il tuo codice di ruolo | iniziali | `USER_CODE` in ogni skill e registro |
| Q2 | I Claude di altre persone con cui scambi file (codici) | nessuno | cartelle dei partner in BRIDGE |
| Q3 | Agente solo cloud in cui esegui le routine | nessuno | percorsi `CLOUD_AGENT` |
| Q4 | Fuso orario | dall'app | orari nei registri |
| Q5 | Cartella radice dei progetti su questo Mac | `~/Documents/00 - CLAUDE PROJECTS` | l'unica cartella concessa a Claude |
| Q6 | Nomi delle cartelle dei canali | POSTOFFICE + BRIDGE | caselle locali e cloud |
| Q7 | I tuoi Mac (nome = utente macOS) | questo Mac | `devices.md`, usato da `/relink` e `/check` |
| Q8 | Dove hai decompresso il kit | — | origine dei modelli |
| Q9–Q11 | Hub, file di note, canale Q&A (domande e risposte) | questa chat | revisione settimanale e `/sitrep all` |
| Q12 | Canali da creare; quali sono privati | — | cartelle; quelle private restano solo in locale |
| Q13 | Cartella cloud condivisa con i partner | nessuna | percorso verso i partner |
| Q14 | Installare il watcher di salute | più tardi (Utente di tutti i giorni: nessun watcher) | `watcher/` (solo da incollare, con disinstallazione) |

## Verifica di sintonia (ultimo passo, circa 5 minuti)
Prima del primo lavoro vero, l'agente scrive che cosa ha capito, in cinque righe brevi:
1. In che cosa vuoi aiuto per prima cosa.
2. Come preferisci che ti chieda (scelte cliccabili, parole semplici, quanto dettaglio).
3. Il tuo livello di fiducia per ambito (di solito L1 ovunque; vedi `CLAUDE_RULES.it.md`, sezione 6).
4. Che cosa non farà mai, in una riga.
5. Che cosa **non** sa ancora o non può fare su questo computer.

Correggi qualsiasi riga; la versione corretta va nel tuo file di regole locali (`CLAUDE_RULES.it.md`, sezione 6; lo crei tu, il kit no). Non serve nulla di personale o delicato: condividi solo ciò che aiuta. L'agente ripete la verifica alla prima revisione settimanale del mese, così resta al passo quando le tue esigenze cambiano.
