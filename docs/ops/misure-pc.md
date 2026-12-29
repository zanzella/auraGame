# Misure del PC: memoria, tempi e disco

Letto sul PC il 2026-12-29, tra le 21:13 e le 21:29 (compito T6), con Unreal 5.9.0. Memoria totale: 15,8 GB.
Durante le misure erano aperti anche Visual Studio (sul progetto), Epic Games Launcher, Discord e Firefox.
"Memoria libera" è la memoria disponibile per tutto il PC. GB = 1024 MB.

## Conclusione

**16 GB bastano per il lavoro di adesso, ma senza margine.** Bastano per tenere l'editor aperto su una mappa semplice,
oppure per compilare con l'editor chiuso. Le due compilazioni complete sono riuscite, però per 2-3 secondi la memoria
libera è scesa sotto 1 GB, fino a **192 MB**. Una mappa vera, con personaggi, nemici ed effetti, non è stata misurata:
non si può dire che 16 GB basteranno per tutto il gioco. Epic consiglia 32 GB (R0-003).

Consigli, senza comprare nulla ora:
- compilare con l'editor chiuso (il comando lo pretende già) e chiudere prima Visual Studio, Discord e il browser,
  se non servono
- rifare queste misure quando ci sarà la prima mappa con nemici, provando anche Play
- riparlare di 32 GB se con l'editor aperto restano liberi meno di 1 GB, se il PC rallenta spesso, o se una
  compilazione fallisce per memoria

## Memoria

| Situazione | Misura | Libera prima | Libera durante | Minimo |
|---|---|---|---|---|
| Editor aperto su `Lvl_Prova`, fermo | 1 | 5,6 GB | 2,5 GB | 2,0 GB (avvio) |
| Editor aperto su `Lvl_Prova`, fermo | 2 | 6,6 GB | 2,5 GB | 2,5 GB |
| Compilazione completa | 1 | 4,3 GB | 2,8 GB in media | **192 MB** |
| Compilazione completa | 2 | 6,1 GB | 4,3 GB in media | **506 MB** |
| Prove automatiche | 1 | 6,3 GB | | 3,1 GB |
| Prove automatiche | 2 | 6,0 GB | | 3,1 GB |

- Con l'editor aperto sono quindi usati circa 13,3 GB su 15,8. L'editor da solo ne occupa 3,8 (4,8-4,9 riservati).
- Il minimo della compilazione dura pochi secondi, verso la fine. Quale passaggio lo causa non è stato accertato.
- Memoria totale promessa ai programmi (RAM più file di paging): al massimo 28,8 GB su un limite di 49,8. Per questo
  Windows ha potuto spostare dati su disco invece di far fallire la compilazione.
- Unreal riduce da solo i lavori in parallelo quando c'è poca memoria: 2 nella prima compilazione, 4 nella seconda,
  su 10 core. Più memoria libera all'inizio significa più lavori insieme.
- Non misurati: Play, editor in uso attivo, editor aperto durante una compilazione, rallentamento percepito da chi usa
  il PC.

## Tempi

| Operazione | Misura 1 | Misura 2 |
|---|---|---|
| Compilazione completa | 1 min 04 s | 0 min 59 s |
| Prove automatiche (1 prova) | 0 min 56 s | 0 min 25 s |
| Avvio dell'editor, tempo scritto da Unreal | 15,5 s | 17,5 s |

La prima esecuzione delle prove veniva subito dopo una compilazione completa.

## Disco

- Liberi su C: circa 91,7 GB.
- Cartella `AuraGame`: 4,8 GB, quasi tutti file che si rigenerano: `Intermediate` 2,6-2,7 GB, `.vs` di Visual Studio
  1,9 GB, `Content` 130 MB, `Binaries` 64 MB, `Saved` 14 MB, `DerivedDataCache` 2 MB.
- Cartella `.git`: 141 MB.
- **Cache condivisa di Unreal: 72,5 GB** in `AppData/Local/UnrealEngine/Common/Zen`. È comune a tutti i progetti
  Unreal del PC, non solo a questo. Non è stata toccata. È il primo posto da guardare se il disco si riempie, ma va
  ridotta solo per scelta di Vasile: dopo, gli altri progetti dovranno ricostruire i loro dati alla prima apertura.

## Come rifare le misure

1. Chiudere l'editor. Per una compilazione completa cancellare `AuraGame/Binaries` e `AuraGame/Intermediate/Build`:
   sono file generati. `Intermediate/ProjectFiles` si può lasciare: serve a Visual Studio e non contiene file compilati.
2. In un terminale avviare il campionamento, una lettura al secondo (Ctrl+C per finire):
   `typeperf "\Memoria\MByte disponibili" "\Memoria\Byte vincolati" -si 1 -f CSV -o misure.csv -y`
   I nomi sono in italiano perché Windows è in italiano; `typeperf -q Memoria` li elenca.
3. In un altro terminale: `python scripts/gioco.py compila`, poi `python scripts/gioco.py prova`.
4. Per l'editor: `UnrealEditor.exe "<repo>/AuraGame/AuraGame.uproject" /Game/Aura/Maps/Lvl_Prova`. Il tempo di avvio è
   la riga `Total Editor Startup Time` in `AuraGame/Saved/Logs/AuraGame.log`.
