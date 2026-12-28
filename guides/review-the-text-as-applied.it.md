# Controlla il testo dove verrà usato
*kit v3 (28 dic 2026) · [English](review-the-text-as-applied.md)*

Chiedi una modifica, l'agente te la mostra, tu dici sì. Quella che hai approvato è una proposta. Quello che legge il tuo cliente è il file. **Controlla il file.**

## Perché la proposta non basta
Un gruppo di Microsoft Research ha dato a 19 modelli lunghi lavori di modifica su documenti: a ogni modifica seguiva quella contraria, quindi alla fine doveva ricomparire l'originale. Dopo 20 passaggi i tre modelli più forti avevano rovinato in media circa il 25% del contenuto [1]. Quasi tutto il danno veniva da pochi errori grossi, non da tante piccole sviste.

Quella prova usava lunghe catene di modifiche; una sola, piccola, dovrebbe rischiare meno. Ma l'errore può stare in una parte che non avevi chiesto di toccare:

| Hai approvato | Nel file |
|---|---|
| un prezzo nuovo | nel riassunto in alto c'è ancora quello vecchio |
| un paragrafo in più | è sparito il paragrafo dopo |
| il testo giusto | è stato salvato in un'altra copia, non in quella che invii |

## La routine in cinque righe
1. **Tieni la versione vecchia** accanto alla nuova, con la data nel nome.
2. **Riapri il file finale** e leggilo lì: il PDF, la pagina, la bozza dell'e-mail. Non la chat.
3. **Confronta vecchio e nuovo.** Ogni differenza deve essere una che hai chiesto tu.
4. **Conta** quello che non deve cambiare: titoli, righe delle tabelle, prezzi, date, nomi, link.
5. **Dai il file finale a un secondo lettore** che non ha visto la chat.

Per un appunto di due righe basta il punto 2. Per un preventivo, un contratto o una pagina web servono tutti.

## Che cosa incollare
Dopo la modifica:

> Riapri dalla cartella il file salvato. Non andare a memoria. Confrontalo con la versione vecchia ed elenca ogni differenza, con le parole di prima e quelle di adesso. Poi conta titoli, righe delle tabelle, prezzi, date e link in tutti e due. Non cambiare niente. Se uno dei due non si apre, dimmelo.

**Chiedi le prove, non un "fatto".** Per il suo strumento di programmazione, Anthropic scrive che "tutti i test sono passati", da solo, dice molto poco [2].

Non hai dato accesso a una cartella? Incolla il testo vecchio e quello finale in una chat nuova e chiedi lo stesso elenco.

Poi controlla tu due o tre punti: anche l'agente può sbagliare a contare.

## Il secondo lettore
Meglio una persona. Va bene anche una chat nuova: un revisore nuovo aiuta davvero, scrive Anthropic, perché non ha visto il ragionamento dietro al lavoro [2]. Dagli solo due cose: il file finale e quello che avevi chiesto.

> Ecco che cosa avevo chiesto e il testo finale. Che cosa manca, è sbagliato o è cambiato senza che lo chiedessi? Lascia perdere lo stile. Se non trovi niente, dillo.

Tieni le ultime due frasi: un revisore a cui chiedi di trovare problemi troverà sempre *qualcosa* [2].

**Se il secondo lettore è un'altra AI, il testo arriva anche alla sua azienda.** Per tutto ciò che riguarda clienti o altre persone, scegli una persona di fiducia.

**Il secondo lettore elenca, tu decidi.** Se poi cambi qualcosa, riparti dal punto 2.

## Quando puoi fermarti
Ogni differenza è una che hai chiesto tu, i conti tornano e hai letto la versione finale dove verrà usata. Annotalo nel registro: data, file, chi l'ha letto.

## Fonti (lette il 24 dic 2026 con un lettore di pagine, in inglese)
[1] [LLMs Corrupt Your Documents When You Delegate](https://arxiv.org/pdf/2604.15597), aprile 2026, copia salvata, appendici lette solo in parte · [2] [Anthropic: best practices for Claude Code](https://code.claude.com/docs/en/best-practices), le parti su controlli e revisione
