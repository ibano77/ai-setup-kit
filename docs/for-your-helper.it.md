# Per chi ti aiuta · kit v3 (28 dic 2026)
*[English](for-your-helper.md)*

Per il parente, il collega o il tecnico che aiuta qualcuno a configurare Claude con questo kit, o che gestisce il Mac. Una pagina. "L'utente" è la persona che userà Claude.

## Prima di toccare qualcosa: tre domande
1. **Di chi è il computer?** È dell'ufficio (Mac o Windows, anche solo per il sito), o manca la password di amministratore: **chiedi prima al proprietario** e aspetta un sì. Il proprietario è chi decide: chi dirige la scuola o l'ufficio, non solo il tecnico. Non farti prestare la password e non cercare un modo per aggirarla.
2. **Claude vedrà dati di pazienti, clienti, alunni o altre persone?** I dati di clienti, pazienti, alunni, cittadini o soci, anche se fai il volontario: **lasciali fuori**, anche i soli nomi. Essere il proprietario dello studio o dell'attività, o un professionista, non basta per cambiare: prima serve una risposta scritta di un consulente privacy o di un avvocato che non sia tu, e in un ufficio, una scuola o un'associazione anche il sì di chi la dirige. Il sì del cliente da solo non basta. I dati di amici o parenti: chiedi a loro. Ogni file che Claude apre viene elaborato sui server di Anthropic. Il tuo sì, o un piano a pagamento, non risolvono la questione.
3. **Il Mac lo usano più persone?** Ognuna deve avere il proprio account macOS e il proprio account Claude. Se usano tutte lo stesso account macOS, fermati: prima il proprietario ne crea uno per l'utente (Impostazioni di Sistema › Utenti e Gruppi › Aggiungi utente). Se Claude è già stato usato in quello condiviso, esci da Claude lì.

**Un PC Windows dell'ufficio?** Solo i passi 1–4, sul sito o nell'app: incollano delle regole nell'account Claude dell'utente, non aprono cartelle e non eseguono niente in un terminale. Decidi quale account e quale e-mail l'ufficio permette. **Un minorenne?** Le condizioni di Anthropic chiedono almeno 18 anni (lette il 24 dic 2026).

## Chi fa che cosa
| Passo | Chi | Con quale account |
|---|---|---|
| Comprare un piano, accettare le condizioni | L'utente | Il suo account Claude |
| [Avvio rapido](../QUICKSTART.it.md), passi 1–4 | L'utente; tu puoi stargli accanto | I suoi account macOS e Claude |
| Avvio rapido, passo 5: scegliere la cartella | **Allow (Consenti) per quella cartella lo preme l'utente, non tu. Quello per cancellare non lo preme nessuno** | Gli stessi |
| La password di un amministratore, se il Mac la chiede ([guida operativa](../setup-kit/runbook/runbook.it.md), passo 3) | La digita l'amministratore del Mac, dopo aver letto a che cosa serve | L'account macOS dell'utente. **Non renderlo amministratore** |
| Caricare i file, rispondere a `/kit-setup` (passi 7 e 8) | L'utente, con te se vuole | Quelli dell'utente |
| La riga nel Terminale (passo 9, facoltativo) | Tu, se sai leggere che cosa fa. Altrimenti saltala | L'account macOS dell'utente |

**Configura tutto dentro l'account macOS dell'utente, non nel tuo.** I permessi per le cartelle concessi da un altro account non gli servono, e alcuni permessi, come la registrazione dello schermo, valgono per tutto il Mac.

## Un secondo accesso sul Mac
Per due o più persone che usano lo stesso accesso. **Chi si sposta?** Chi ha meno cose nel vecchio accesso; l'altra persona resta. Prima di cominciare scrivi l'indirizzo della pagina Avvio rapido. Lo fa un amministratore; circa dieci minuti (una stima). Dalla [pagina di aiuto di Apple](https://support.apple.com/guide/mac-help/add-a-user-or-group-mchl3e281fc9/27/mac/27), letta il 24 dic 2026; i nomi italiani dei pulsanti non sono verificati.
1. Apri menu Apple › Impostazioni di Sistema › Utenti e Gruppi e clicca **Aggiungi utente** (Add User). Il Mac può chiedere una password.
2. Accanto a Nuovo utente (New User) scegli **Standard**. Scrivi un nome e una password per la nuova persona, poi clicca **Crea utente** (Create User).
3. Menu Apple › **Esci** (Log Out), poi entra con il nome nuovo. La scrivania è vuota: non hai perso niente. Le vecchie foto e i vecchi documenti restano nel vecchio accesso. Per tornare indietro: Esci e scegli il vecchio nome.
4. Claude era già aperto nel vecchio accesso? Esci da Claude lì. Poi fai l'Avvio rapido in quello nuovo.

## Password
- **Non mandare mai una password o un codice per messaggio, e-mail o chat**, e non chiederli mai. L'utente scrive la sua, l'amministratore scrive la sua.
- Aiuti a distanza? Condividete lo schermo, e guarda altrove mentre scrive.
- Non accedere al tuo account Claude sul suo Mac.

## Se la risposta è no
No per il Mac: l'utente può fare i passi 1–4 su un computer suo. No per i dati: il kit funziona lo stesso, con esempi inventati o con file che non contengono dati di nessuno.

## Che cosa lasci
Compila queste righe insieme all'utente e lasciagliele. Non scrivere password né nomi.
```
Data: ____   Mac: ____   Nell'account macOS dell'utente: sì/no
Il proprietario ha detto sì: sì/no    Dati di altre persone: tenuti fuori / sì scritto del ____
Interruttore dell'addestramento: acceso/spento   Sotto la casella del messaggio: Manuale (Manual) sì/no
Regole incollate, e dove: ____   Tre domande di prova superate: sì/no
Cartella che Claude può aprire: ____   Computer use: spento/acceso
Diritti di amministratore di un kit precedente: tolti/mai dati
Controllo in background (watcher) installato: sì/no
Non fatto, o in dubbio: ____
```
**Prima di andare via mostragli due cose**: il pulsante Stop e [come spegnere tutto](switch-off.it.md).
