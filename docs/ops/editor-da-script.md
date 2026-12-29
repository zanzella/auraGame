# Lavorare nell'editor con uno script

Verificato il 2026-12-29 con Unreal 5.9.0 (compito T5 della fase 1.1). `python` è quello indicato in `HOW_WE_WORK.md`.

## I comandi

L'editor deve essere chiuso su questo progetto: se è aperto, il comando si ferma e lo dice, non lo chiude mai.

- Eseguire uno script: `python scripts/gioco.py script <file.py> [argomenti...]`
- Creare o sistemare la mappa di prova: `python scripts/gioco.py script scripts/editor/crea_mappa_prova.py`
- Controllarla senza modificarla: lo stesso comando con `--controlla` in fondo.

Ogni avvio dura circa 20 secondi. Il comando esce con 0 solo se Unreal esce con 0, il log contiene
`Python script executed successfully` e Python non ha scritto errori. Se lo script fallisce esce con 7 e mostra gli
errori. Il log completo è in `AuraGame/Saved/Gioco/script-<data>/unreal.log`; restano i 5 più recenti.
Il percorso dello script non può contenere spazi.

## La mappa di prova

`/Game/Aura/Maps/Lvl_Prova` contiene `Prova_Pavimento` (40 x 40 metri, superficie ad altezza 0), `Prova_Luce` (luce
direzionale) e `Prova_Partenza` (dove appare il giocatore). Rilanciare lo script non crea doppioni: rimette a posto
solo questi tre oggetti, riconosciuti dal nome, e non tocca gli altri. Se sposti a mano uno dei tre, lo script lo
riporta al suo posto. Se non serve cambiare nulla, il file non viene riscritto.

## Che cosa funziona da script (provato)

- creare una mappa, aprirla, salvarla e riaprirla in un avvio separato
- aggiungere oggetti, dare loro un nome, posizione, rotazione, grandezza, modello 3D e tipo di luce
- leggere gli oggetti di una mappa e controllarne i valori
- leggere le impostazioni grafiche in uso e i collegamenti tra i file (compito T4, `cookbook/C0003.md`)

## Che cosa non è stato ancora provato

- creare materiali, Blueprint, animazioni o interfacce da script
- operazioni che usano la scheda grafica: il comando lavora senza grafica (`-nullrhi`), quindi niente immagini della
  mappa e niente calcolo delle luci

## Che cosa resta a Vasile

- guardare la mappa nell'editor e dire se l'aspetto va bene: gli script controllano i valori, non il risultato visivo.
  Il cielo sarà probabilmente nero, perché la mappa ha solo una luce (non ancora guardato)
- provare il gioco con Play e giudicare movimento, telecamera e sensazioni
- chiudere l'editor prima che un agente lanci un comando, e salvare prima il proprio lavoro

## Regola prima di ogni modifica

Salvare in git prima di lanciare uno script che cambia mappe o altri contenuti: questi file non si possono confrontare
riga per riga, quindi git è il modo per tornare indietro.

## Collegamento Unreal MCP (spento, facoltativo)

Permette a un programma di intelligenza artificiale di comandare l'editor aperto. Nel progetto è spento e gli agenti
non lo usano. Questi passi vengono dalla documentazione di Epic (R1.1-006) e non sono stati provati qui:

1. nell'editor, Edit > Plugins, cercare "Unreal MCP", accenderlo e riavviare
2. nelle preferenze dell'editor, Agentic Workflows > Model Context Protocol, accendere Auto Start Server

L'indirizzo è `http://127.0.0.1:8000/mcp`. Non ha password: deve restare solo su questo PC. Non aprire la porta 8000 sul
router o nel firewall, e spegnerlo dopo l'uso.
