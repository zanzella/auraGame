# Generation 1 — Arena di prova

Goal: una piccola arena giocabile in Unreal Engine 5, su PC, dove un personaggio con due armi diverse affronta un nemico normale e un miniboss, per capire se il combattimento è divertente e stabile prima di costruire il resto del gioco.
Done-criteria: l'arena si gioca dall'inizio alla fine senza blocchi (nemico normale, poi miniboss, vittoria o sconfitta, si ricomincia); funzionano movimento, telecamera, combo delle due armi, Vigore, parata, parry perfetto, stun, finisher, danni, interfaccia e feedback; le stesse azioni funzionano anche in una prova di rete locale a due giocatori; tutti i numeri stanno in tabelle modificabili e sono segnati come provvisori; Vasile ha giocato e ha dato il suo giudizio scritto.

Questa generazione copre le fasi 0, 1 e 2 della roadmap e la sua sezione "Priorità del primo prototipo". Tutto il resto del progetto resta nella roadmap per le generazioni successive (vedi "Cosa resta fuori").

## Phases

- 1.1 Officina: installa Unreal, crea il progetto vuoto e fissa l'architettura del gioco | milestone: il progetto Unreal vuoto si compila e si apre sul PC di Vasile, un solo comando compila ed esegue un primo test automatico con esito verde, tutto è salvato in git, e Vasile ha approvato il documento di architettura | scope: installazione di Epic Games Launcher e Unreal (a mano, con guida passo passo) e aggiornamento di Visual Studio; versioni fissate e scritte; progetto C++ in una sua cartella del repository; regole git e Git LFS per i file di Unreal; una copia di sicurezza fuori dal PC; comando unico di compilazione e test; prova di come gli agenti possono comandare l'editor; misura di memoria e spazio; documento di architettura (cartelle, moduli, classi principali, abilità, rete, dati, nemici) da approvare prima di creare molti file; ricerca: R0-001, R0-003 | depends: — | status: open | phase-end: phase-ends/PhaseEnd_Phase1.1.md
- 1.2 Movimento: personaggio in terza persona con telecamera, corsa, schivata e aggancio del bersaglio | milestone: Vasile muove il personaggio nella mappa di prova con tastiera e mouse e con un controller, corre, schiva e aggancia un bersaglio, la telecamera resta leggibile, i tasti si possono cambiare e non ci sono errori bloccanti | scope: personaggio C++ con il componente di movimento standard di Unreal; camminata, corsa e schivata; telecamera con collisioni; aggancio del bersaglio, che la roadmap lascia opzionale e che si può spegnere; Enhanced Input con tasti rimappabili; mappa di prova con forme semplici; animazioni provvisorie; schivata provata anche in rete locale a due giocatori; ricerca: R0-001, R0-002 | depends: 1.1 | status: open | phase-end: phase-ends/PhaseEnd_Phase1.2.md
- 1.3 Attacco: due armi con combo diverse, danni, Vita e Vigore contro un manichino | milestone: con ognuna delle due armi Vasile esegue attacchi leggeri, pesanti e la combo completa su un manichino, vede scendere la Vita del manichino e il proprio Vigore, e sente che le due armi si usano in modo diverso | scope: base delle abilità e degli attributi (solo Vita e Vigore); il Vigore costa anche a corsa e schivata; attacco leggero e pesante, combo con finestre di input; due armi definite nei dati (danni, portata, velocità, costo, animazioni); danno deciso dal server; barre semplici di Vita e Vigore; test automatici su danni, costi e combo; ricerca: R0-001, R0-002 | depends: 1.2 | status: open | phase-end: phase-ends/PhaseEnd_Phase1.3.md
- 1.4 Difesa: parata, parry perfetto, stordimento e finisher contro un manichino che attacca | milestone: contro un manichino che colpisce a ritmo fisso Vasile riesce a parare, a fare un parry perfetto che respinge il colpo leggero, a stordire il bersaglio e a chiudere con una finisher, e i test automatici confermano le regole del parry scritte nel GDD | scope: parata normale; parry perfetto con finestra stretta, che riduce molto il danno senza azzerarlo, costa meno Vigore della parata e respinge gli attacchi leggeri; equilibrio e stordimento; almeno due finisher, solo su bersaglio stordito o con pochissima Vita, con protezione contro la ripetizione; reazioni ai colpi e morte; ricerca: R0-001, R0-002 | depends: 1.3 | status: open | phase-end: phase-ends/PhaseEnd_Phase1.4.md
- 1.5 Nemico: un nemico normale che si muove, avvisa prima di colpire e reagisce | milestone: Vasile combatte da solo contro un nemico normale che lo vede, lo insegue, annuncia i colpi con un gesto leggibile e reagisce a parry, stordimento e finisher; il nemico può vincere e può essere sconfitto | scope: intelligenza con stati chiari (attesa, inseguimento, attacco, recupero, stordito, morto); due o tre attacchi leggibili, tra cui uno leggero da respingere con il parry; stesse regole di danno del giocatore; barra della Vita; sconfitta del giocatore e ripartenza semplice; valori del nemico nei dati; ricerca: R0-001, per il comportamento del nemico serve una ricerca nuova nella fase | depends: 1.4 | status: open | phase-end: phase-ends/PhaseEnd_Phase1.5.md
- 1.6 Miniboss: l'arena completa, con nemico normale, miniboss, vittoria, sconfitta e ripartenza | milestone: Vasile gioca l'arena dall'inizio alla fine: batte il nemico normale, affronta un miniboss con attacchi propri e un cambio di comportamento a metà Vita, vede l'esito e può ricominciare senza chiudere il gioco | scope: miniboss costruito sulla base del nemico normale, con attacchi più lenti e pesanti, più resistenza allo stordimento e una seconda fase semplice; mappa dell'arena con forme semplici; ordine dell'incontro; schermate di vittoria e sconfitta; barra del miniboss; ricerca: nessun rapporto sul miniboss, la fase lo cerca | depends: 1.5 | status: open | phase-end: phase-ends/PhaseEnd_Phase1.6.md
- 1.7 Feedback: suoni, effetti e colpi che si sentono, aggiunti uno strato alla volta | milestone: Vasile gioca l'arena accendendo e spegnendo ogni strato di feedback, e sceglie quali tenere perché rendono i colpi più chiari e più forti | scope: strati separati, ognuno con il suo interruttore: breve pausa sull'impatto, scossa della telecamera, suoni, effetti visivi, segnali di parry e stordimento; interfaccia più leggibile; misura della fluidità sul PC di Vasile dopo ogni strato; ricerca: R0-002 per i suoni | depends: 1.6 | status: open | phase-end: phase-ends/PhaseEnd_Phase1.7.md
- 1.8 Verifica: partite di prova, regolazione dei numeri e giudizio finale sul combattimento | milestone: Vasile gioca più partite complete su una versione avviabile fuori dall'editor, scrive il suo giudizio su ogni punto (movimento, combo, Vigore, parry, stordimento, finisher, danni, interfaccia, feedback), i problemi bloccanti sono risolti e si decide se passare alla generazione 2 | scope: scheda di prova in italiano semplice; regolazione dei numeri solo nelle tabelle; correzione dei difetti; prova di rete locale con un host e due client, anche con ritardo simulato; versione per Windows; elenco onesto di cosa è finito, provvisorio o mancante; nessuna funzione nuova; ricerca: R0-001 | depends: 1.7 | status: open | phase-end: phase-ends/PhaseEnd_Phase1.8.md

## Ordering rationale

- 1.1 viene prima perché oggi Unreal non è installato: senza motore, compilazione e test nessun'altra fase può dimostrare nulla. Il documento di architettura sta qui perché il prompt tecnico chiede di proporre la struttura e aspettare l'approvazione prima di creare molti file, e perché le scelte di rete costano molto se cambiate dopo.
- 1.2 viene prima del combattimento perché attacchi, schivate e telecamera si appoggiano sul movimento.
- 1.3 viene prima di 1.4 perché parata, parry e stordimento modificano un danno che deve già esistere. Il manichino permette di provarli senza aspettare un nemico intelligente.
- 1.5 viene dopo 1.4 perché il nemico deve reagire a parry, stordimento e finisher. 1.6 riusa il nemico di 1.5 e aggiunge solo ciò che rende speciale il miniboss.
- 1.7 viene dopo l'incontro completo: suoni ed effetti non devono nascondere un combattimento che non funziona. Ogni strato si può spegnere, così si vede se aiuta davvero.
- 1.8 è una fase a sé perché giudicare il divertimento è lo scopo della generazione, e può farlo solo una persona che gioca.

## Scelte tecniche proposte

Sono la base di partenza. La fase 1.1 le controlla sul PC e le scrive nel documento di architettura, che Vasile approva.

- **Versione: Unreal 5.8.4.** La 5.9 è uscita il 10 dicembre 2026 e non risultano ancora correzioni pubblicate; la 5.8 ne ha già ricevute quattro. La 5.8 include già il collegamento sperimentale tra editor e agenti, e il progetto di animazioni gratuito di Epic ha una versione per la 5.8. Passare più avanti alla 5.9 è possibile, tornare indietro no. Fonte: R0-003, R0-002.
- **Compilatore.** Visual Studio 2026 è già installato con i componenti per i giochi. Va aggiornato il compilatore 14.50: c'è la 14.50.35717, Epic consiglia almeno la 14.50.35723. Sul PC c'è anche la 14.52, che Epic non nomina: il progetto deve usare la 14.50 in modo esplicito. Epic indica .NET 10 e sul PC c'è solo l'SDK 11: la fase controlla se serve aggiungerlo. Fonte: R0-003.
- **Base del progetto.** Modello "Third Person" in C++ senza varianti. La variante "Combat" di Epic serve solo da leggere: non abbiamo conferma che sia adatta alla rete. Fonte: R0-002.
- **Abilità: Gameplay Ability System**, il sistema di Unreal per attributi, costi e abilità. Costa di più all'inizio, ma gestisce già la rete e servirà per gli otto Chip, i tempi di ricarica e il Mana. Si usa solo la parte necessaria all'arena. Proposta: per il giocatore il sistema vive nel PlayerState, che sopravvive alla morte del personaggio; per i nemici vive nel personaggio. Fonte: R0-001.
- **Movimento: il componente standard di Unreal** (CharacterMovementComponent). Il nuovo sistema "Mover" è ancora sperimentale. Attacchi e schivate usano le animazioni "montage", l'unica strada in rete descritta dallo staff di Epic. Fonte: R0-001.
- **Dati.** I numeri stanno in tabelle importate da file CSV, che in git si leggono e si confrontano come testo. Il comando di test controlla che i valori nel gioco siano uguali ai file, perché sono segnalate importazioni fallite in silenzio. Fonte: R0-001.
- **Le due armi: spada (combo di 4-5 colpi) e spadone (combo di 3 colpi).** Sono due stili lontani tra loro, previsti dal GDD, e per entrambi esistono pacchetti di animazioni per il manichino di Unreal. Prezzo e licenza vanno controllati prima di scaricarli. Fonte: R0-002.

## Chi fa cosa

**Vasile, a mano, con istruzioni passo passo:**
- creare o usare l'account Epic, installare il Launcher e Unreal, aggiornare Visual Studio;
- scaricare animazioni, armi e suoni gratuiti da Fab, Mixamo e siti simili, perché servono i suoi account e l'accettazione delle licenze;
- giocare e dire che cosa non va. Nessun test automatico può dire se il combattimento è divertente.

**Gli agenti:**
- scrivono il codice C++, i test e le tabelle dei dati, compilano e controllano;
- lavorano nell'editor dove è possibile: mappe con forme semplici, importazioni, impostazioni, interfaccia;
- preparano per Vasile guide brevi in italiano per ogni passo manuale.

**Come gli agenti comandano l'editor.** Unreal 5.8 ha un collegamento sperimentale (Unreal MCP) e nell'ambiente di Claude c'è già la guida per usarlo. Però gli agenti che eseguono i compiti oggi non hanno quello strumento nella loro lista. La fase 1.1 prova quindi per prima la strada che non ne ha bisogno: script Python lanciati nell'editor da riga di comando, ripetibili e salvati in git. Il collegamento sperimentale resta un aiuto in più, non una condizione. Quello che nessuna delle due strade riesce a fare diventa un passo guidato per Vasile.

## Standing constraints

- **Il GDD è la fonte di verità.** Trama, sistemi, regole dei Chip, fusioni e cooperativa non cambiano senza l'approvazione di Vasile.
- **Cooperativa predisposta dall'inizio.** Il server decide danni, Vigore, parry, stordimento, finisher e morte. Nessuna regola importante vive solo sul computer del giocatore. Dalla fase 1.2 in poi ogni fase prova le sue azioni nuove nell'editor con un host e un client. Sessioni online, inviti e progressione condivisa vengono dopo.
- **Numeri provvisori.** Danni, costi, finestre di tempo e Vita stanno nei dati, mai nel codice, e sono segnati come provvisori finché Vasile non li approva.
- **Sempre avviabile.** Alla fine di ogni fase il progetto si compila, si apre e passa tutti i test, compresi quelli delle fasi precedenti.
- **Segnaposto dichiarati.** Ogni animazione, modello o suono provvisorio è scritto in un elenco con origine, licenza e data. Niente personaggi, nomi o materiali presi da altri giochi.
- **File scaricati e git.** I pacchetti di altri autori possono stare solo in un repository privato, oppure restano fuori da git. Mai in un repository pubblico.
- **File di Unreal in git.** Mappe e asset sono binari: vanno in Git LFS, non si possono unire a mano e li modifica una sola persona o un solo agente alla volta. Si salva in git prima di ogni modifica fatta da script o dal collegamento con l'editor.
- **Editor e compilazione.** La compilazione da riga di comando parte con l'editor chiuso. Gli agenti avvisano prima di averne bisogno e non chiudono mai l'editor di Vasile.
- **PC con 16 GB di memoria.** Epic ne consiglia 32. Il progetto parte con impostazioni grafiche leggere e la fase 1.1 misura l'uso reale. Nessun acquisto è previsto: se la memoria blocca il lavoro, Claude lo dice con i numeri.
- **Sicurezza.** Il collegamento con l'editor non ha password: resta solo sul PC locale e si accende quando serve.
- **Principiante.** Guide, domande e riepiloghi per Vasile sono in italiano semplice, un passo alla volta, con ciò che deve vedere sullo schermo.
- **Consegna di ogni fase**, come chiede il prompt tecnico: requisiti coperti, file creati, come avviare, test eseguiti con i risultati, limiti noti, che cosa funziona davvero.

## Rischi

- **Spazio su disco.** Ci sono circa 99 GB liberi. Epic non pubblica la dimensione dell'installazione; gli utenti parlano di circa 55 GB installati e, senza conferma, di 120-130 GB temporanei. La fase 1.1 legge la dimensione nel Launcher prima di scaricare, installa solo i componenti per Windows e punta ad avere almeno 150 GB liberi. Fortnite occupa 32 GB e Rocket League 44 GB; che cosa togliere lo decide solo Vasile. Fonte: R0-003.
- **Launcher.** Il registro di Windows indica l'Epic Games Launcher in una cartella che non esiste più: probabilmente va reinstallato.
- **Animazioni gratuite.** Nessun pacchetto verificato copre tutto: schivata, parata, parry, stordimento e finisher potrebbero arrivare da fonti diverse e vanno adattati al manichino. Se una manca si usa un'animazione simile, dichiarata come segnaposto. Fonte: R0-002.
- **Comandi di test.** Alcune opzioni da riga di comando di Unreal sono confermate solo da forum. La fase 1.1 le prova, e controlla anche che un test sbagliato apposta faccia fallire il comando. Fonte: R0-001.
- **Combattimento in rete.** Le informazioni su schivate e colpi in rete sono poche e vecchie. Per questo la prova a due giocatori comincia nella fase 1.2 e non alla fine. Fonte: R0-001.
- **Divertimento.** Se nella fase 1.8 il combattimento non convince, si resta su questa arena: la roadmap dice di passare al primo livello solo quando è divertente e stabile.

## Cosa resta fuori

Niente è cancellato: ogni voce resta nella roadmap per una generazione successiva.

- Magia, Mana e abilità attive; gli altri attributi, esperienza, livelli, recupero dell'esperienza dopo la morte e salvataggi (fase 3 della roadmap e successive).
- Gli otto Chip, le loro Ultimate e le 28 fusioni (fasi 4 e 5).
- Altre armi, armature, potenziamenti, monete e materiali (fase 6).
- Altri nemici, boss a più fasi, la prima area e la storia (fasi 7 e 8).
- Cooperativa completa da 2 a 4 giocatori (fase 9), altri mondi, campagna e rifinitura finale (fasi da 10 a 12).
- Animazioni, modelli e suoni originali: prima si verifica il combattimento con i segnaposto.

## Research

- R0-001: abilità, movimento in rete, prove cooperative, test automatici, git per Unreal.
- R0-002: modello di partenza, animazioni e suoni gratuiti, licenze.
- R0-003: versione di Unreal, Visual Studio, spazio, memoria, collegamento tra editor e agenti.

## Changes

