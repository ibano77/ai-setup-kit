# RDP: conservare ciò che le chat hanno imparato · kit v3 (28 dic 2026)
*[English](README.md)*
RDP sta per **Raw · Distilled · Pearls**: grezzo, distillato, perle. È facoltativo e **resta spento finché non lo attivi**. Serve se vuoi che decisioni e scoperte sopravvivano a una chat lunga o chiusa, così una chat nuova non riparte da zero.

**Prima controlla se iCloud sincronizza la tua cartella dei progetti.** Di norma sta in Documenti, che iCloud può copiare sui server di Apple. Quello che deve restare su questo Mac va in una cartella che nessun servizio cloud sincronizza.

## Distillato (consigliato, se usi RDP)
- A ogni traguardo (un compito finito, una decisione presa, una chat che sta per chiudersi) l'agente scrive un breve riepilogo in un file.
- Dove: una sola cartella semplice fuori da ogni progetto, così ogni chat può leggerla: `<cartella dei progetti>/RDP/DISTILLED/<CANALE>/YYYYMMDD-HHMM_<slug>.md`. Il canale è l'area di lavoro, per esempio CASA.
- Ogni riga dice da dove viene:
  - `[you]` l'hai detto tu;
  - `[you GO on AI proposal]` l'ha proposto l'AI e tu l'hai approvato;
  - `[AI, not adopted]` l'ha proposto l'AI e non è stato adottato;
  - `[reviewer]` viene da un secondo parere (un altro modello o una persona).
- Per scrivere in una cartella che hai concesso non serve un sì ([regole](../../rules/CLAUDE_RULES.it.md), sezione 3). L'agente ti dice che ha scritto il file e lo annota nel registro.

## Grezzo (facoltativo, non promesso)
- Grezzo vuol dire le trascrizioni complete delle chat. Contengono tutto ciò che hai detto, quindi **restano su questo Mac**: mai in una cartella sincronizzata, mai in un repository di codice, mai nella memoria dell'app. L'app dell'agente elabora comunque sui server del fornitore i file che apre.
- Il kit **non** promette un modo per salvarle. Se la tua app permette a un agente di leggere la propria cronologia dipende dal piano e dalle impostazioni. Non l'abbiamo provato.
- Se tieni una copia online di ogni file, le trascrizioni grezze sono l'eccezione, salvo tua diversa decisione.

## Perle
- Singole righe da tenere per sempre: una frase, una decisione, una lezione. Le scegli solo tu. L'agente può proporne alcune, segnate `[AI, not adopted]` finché non scegli.

## Attivare e disattivare
- Per attivarlo: scrivi "Leggi setup-kit/modules/rdp/README.it.md nella cartella del kit e attiva RDP" nella tua chat principale; l'agente crea le cartelle. Poi **incolla questa riga nelle tue istruzioni di Claude**, altrimenti le altre chat non lo sanno: `A ogni traguardo scrivi un file RDP distillato: codici di ruolo al posto dei nomi, niente password, niente su clienti o pazienti. Mai per un canale privato. Nel dubbio, chiedimelo prima.`
- Per disattivarlo: togli quella riga e scrivi "disattiva RDP". Non viene cancellato nulla; le cartelle restano dove sono.
