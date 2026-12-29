# Copiare il progetto su GitHub

Il repository esiste già ed è vuoto: https://github.com/zanzella/auraGame. È già collegato al progetto sul tuo PC. Devi solo inviare i file. Gli agenti non inviano mai nulla: lo fai sempre tu.

## Prima di inviare: una scelta
Il repository è **pubblico**: chiunque può vedere e scaricare tutto quello che invii. Oltre al gioco ci sono i documenti di design, i piani di lavoro e le note delle nostre decisioni.

In ogni salvataggio ci sono anche il tuo nome e l'indirizzo email configurato in git. Una volta pubblicati, non si possono ritirare con certezza. **Rispondi prima a Claude su questo punto**, poi continua.

## Primo invio

1. **Chiudi l'editor di Unreal.**

2. **Apri PowerShell.** Premi il tasto Windows, scrivi `powershell` e premi Invio.

3. **Vai nella cartella del progetto.** Copia questa riga e premi Invio:

   ```
   cd C:\Users\zanto\aura
   ```

4. **Invia tutto.** Copia questa riga e premi Invio:

   ```
   git push -u origin master
   ```

   Può aprirsi una finestra di accesso a GitHub. Scegli l'accesso dal browser ed entra con l'account `zanzella`. Non scrivere mai la password in chat.

5. **Aspetta la fine.** I file grandi sono circa 137 MB: il tempo dipende dalla tua connessione. Non chiudere la finestra.
   Devi vedere: una riga che contiene `master -> master`, e nessuna riga che inizia con `error` o `fatal`.

6. **Controlla sulla pagina.** Apri https://github.com/zanzella/auraGame.
   Devi vedere: le cartelle `AuraGame`, `docs` e `scripts`, e la scritta "Public" vicino al nome.

7. **Scrivi a Claude che hai inviato.** Noi confrontiamo la copia con il PC e la riscarichiamo per provare che i file di Unreal siano completi.

## Dopo ogni fase
Quando Claude dice che la fase è chiusa, ripeti i passi 2 e 3, poi scrivi:

```
git push
```

Se compare `Everything up-to-date`, la copia era già aggiornata.
Invia quando nessun agente sta lavorando: ogni nuovo salvataggio sul PC resta fuori dalla copia fino all'invio successivo.

## Se qualcosa va storto
Non usare mai `--force` e non cancellare il repository. Copia il messaggio e mandalo a Claude. I casi più probabili:

- **Parla di spazio o di quota** (parole come `quota`, `storage` o `budget`): GitHub offre gratis 10 GiB di spazio e 10 GiB di traffico al mese per i file grandi, in totale su tutti i tuoi repository. Non comprare nulla: il progetto sul PC è al sicuro. Dillo a Claude.
- **Accesso rifiutato** (`403`, `Permission denied` o `Repository not found`): probabilmente sei entrato con un altro account. Dillo a Claude.
- **Parla di email privata** (`GH007`): il tuo account GitHub blocca la pubblicazione dell'indirizzo email. Non togliere il blocco: dillo a Claude.
- **`rejected` o `fetch first`:** su GitHub c'è qualcosa che sul PC manca. Dillo a Claude.
- **La connessione cade:** ripeti lo stesso comando.
