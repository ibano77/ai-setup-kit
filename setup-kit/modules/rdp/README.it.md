# RDP — conservare ciò che le chat hanno imparato (modulo facoltativo, bozza, kit v2c)
RDP sta per **Raw · Distilled · Pearls** (grezzo · distillato · perle). È **spento per impostazione predefinita**. Attivalo se vuoi che decisioni e scoperte sopravvivano alle chat lunghe o chiuse, così una chat nuova non le reinventa.

## Distillato (consigliato, se usi RDP)
- A ogni traguardo (un compito finito, una decisione presa, una chat che sta per essere chiusa) l'agente scrive un breve file di riepilogo.
- Dove: una sola cartella semplice fuori da ogni progetto, così ogni chat può leggerla: `<cartella dei progetti>/RDP/DISTILLED/<CANALE>/YYYYMMDD-HHMM_<slug>.md`.
- Ogni riga indica la sua origine:
  - `[you]` l'hai detto tu;
  - `[you GO on AI proposal]` l'ha proposto l'AI e tu l'hai approvato;
  - `[AI, not adopted]` l'ha proposto l'AI e non è stato adottato;
  - `[reviewer]` viene da un secondo parere (un altro modello o una persona).
- Scrivere nella cartella concessa è libero secondo la sezione 3 delle regole, quindi non serve un sì; l'agente ti dice che ha scritto il file e lo registra.

## Grezzo (facoltativo, non promesso)
- Grezzo significa le trascrizioni complete delle chat. Contengono tutto ciò che hai detto, quindi restano **solo in locale**: mai sincronizzate su un cloud, mai in un repository, mai nella memoria dell'app.
- Il kit **non** promette un modo per catturarle. Se la tua app permette a un agente di leggere la propria cronologia dipende dal piano e dalle impostazioni ed è non testato (2026-12-05).
- Se segui l'abitudine "ogni file ha una copia online", le trascrizioni grezze sono l'eccezione: un archivio privato resta sul tuo Mac salvo diversa decisione.

## Perle
- Singole righe da tenere per sempre: una frase, una decisione, una lezione. Le scegli solo tu; l'agente può proporre candidate, segnate `[AI, not adopted]` finché non scegli.

## Accendere e spegnere
- Acceso: scrivi "attiva RDP" nella chat principale. L'agente crea le cartelle (libero) e aggiunge "scrivere il distillato" alle abitudini dei traguardi.
- Spento: dillo. Non viene cancellato nulla; le cartelle restano dove sono.
