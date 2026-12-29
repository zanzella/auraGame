# Creare il progetto AuraGame

Non devi installare né aggiornare nulla: Unreal 5.9 e il compilatore sono già sul tuo PC.

I nomi tra virgolette sono quelli inglesi trovati nei file di Unreal 5.9. Dove scrivo "simile a" non ho potuto controllare il nome esatto. Se l'editor è in italiano, i nomi possono essere tradotti.

## Prima di iniziare
Chiudi i programmi pesanti, come giochi e browser con molte schede: Unreal ha bisogno di memoria e sul PC ce ne sono 16 GB.

## Passi

1. **Apri Unreal 5.9.** Nell'Epic Games Launcher vai nella sezione Unreal Engine, poi in una scheda simile a "Library", e avvia la versione 5.9 con un pulsante simile a "Launch".
   Devi vedere: una finestra per scegliere o creare un progetto. La prima apertura può essere lenta.

2. **Scegli il modello.** Apri la categoria "Games" e seleziona "Third Person".
   Devi vedere: la descrizione di un personaggio visto da dietro le spalle.

3. **Imposta le opzioni.**
   - Tra "BLUEPRINT" e "C++" scegli **C++**. È la scelta più importante.
   - "Variant": **None**.
   - "Target Platform" e "Quality Preset": lascia i valori proposti.
   - Se vedi una voce simile a "Starter Content", lasciala spenta. Nella 5.9 potrebbe non esserci: va bene così.

4. **Imposta posizione e nome.**
   - "Project Location": `C:\Users\zanto\aura`
   - "Project Name": `AuraGame`, senza spazi e con le due maiuscole.

   Unreal crea da solo la cartella `AuraGame`: non prepararla tu.

5. **Premi "Create" e aspetta.** Unreal prepara il codice e lo compila. Può volerci parecchio: non chiudere le finestre che si aprono.
   Devi vedere: l'editor con una scena 3D. Potrebbe aprirsi anche Visual Studio: puoi chiuderlo.

6. **Prova il gioco.** Premi il pulsante a triangolo verde, simile a "Play", in alto. Fai clic dentro la scena, poi muoviti con W, A, S, D e guarda intorno con il mouse.
   Devi vedere: il personaggio che cammina e la telecamera che lo segue. Premi Esc per fermare la prova.

7. **Chiudi l'editor.** Se chiede di salvare, salva tutto.

## Quando hai finito
Scrivi a Claude che il progetto è creato. Il file `C:\Users\zanto\aura\AuraGame\AuraGame.uproject` deve esistere: lo controlliamo noi.

**Non salvare ancora `AuraGame` su GitHub** (niente commit e niente push di quella cartella). Il repository è pubblico: prima vanno preparate le regole per i file di Unreal e va chiarito quali contenuti di Epic si possono pubblicare.

## Se qualcosa va storto
- **"No compiler was found" o "Missing Compiler":** non installare nulla. Manda a Claude una foto del messaggio.
- **"The project could not be compiled":** premi "Cancel" e manda a Claude il testo dell'errore.
- **Hai scelto Blueprint, un altro nome o un'altra cartella:** non cancellare e non spostare nulla. Dillo a Claude.
- **Il PC è molto lento:** aspetta che finisca la preparazione. Se resta bloccato a lungo, scrivilo a Claude.
