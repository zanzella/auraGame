# Architettura di Aura — generazione 1, arena di prova

Stato: **proposta, in attesa dell'approvazione di Vasile** (29 dicembre 2026). Unreal 5.9.0.
Il GDD resta la fonte di verità sul gioco. Questo documento dice solo come lo costruiamo.

## 1. L'essenziale

L'architettura è la pianta della casa: dove sta ogni pezzo, che cosa fa e chi comanda. Qui non c'è ancora codice nuovo.

- **Un solo blocco di codice** per il gioco, diviso in cartelle per argomento.
- **Le azioni** (schivata, attacco, parata, finisher) usano il sistema di abilità già incluso in Unreal.
- **Il server decide.** Il server è il computer che ospita la partita. Se giochi da solo è il tuo stesso PC. Danni, Vigore, parry, stordimento e morte li decide sempre lui.
- **I numeri stanno in file CSV**, cioè tabelle di testo che si aprono anche con Excel. Finché non li approvi sono segnati `PROVVISORIO`.
- **Il nemico** segue uno schema a stati: aspetta, insegue, attacca, recupera, è stordito, è morto.
- **Animazioni, modelli e suoni** sono segnaposto dichiarati, da sostituire più avanti.

```
 Tastiera / controller
          |
          v
 PERSONAGGIO DEL GIOCATORE                      NEMICO
 si muove, ha la telecamera                     si muove, ha uno schema a stati
          |                                          |
          | chiede un'azione                         | chiede un'azione
          v                                          v
 +---------------------------- SERVER ----------------------------+
 |  ABILITA'  ->  il colpo tocca?  ->  REGOLE DEL DANNO           |
 |  schivata, attacco, parata          parry, stordimento, morte  |
 |                       ^                       |                |
 |                       |                       v                |
 |              NUMERI (tabelle CSV)      VITA e VIGORE           |
 +----------------------------------------------------------------+
          |
          v
 Tutti i computer mostrano animazioni, barre, suoni ed effetti
```

Le scelte che costano se cambiate dopo sono nella sezione 13, ognuna con un consiglio.

**Come leggere le fonti.** `R0-001` e simili sono rapporti di ricerca in `phase-ends/`. `UE/` indica la cartella di Unreal 5.9 su questo PC. "GDD §5" è la sezione 5 del GDD. "Prompt" è il prompt tecnico. "Piano" è `GENERATION_PLAN.md`. **[INCERTO]** segna ciò che non abbiamo ancora provato, con la fase che lo proverà. **[SCELTA NOSTRA]** segna una scelta fatta per ragionamento, senza una fonte esterna che la imponga.

## 2. Cartelle e nomi

### Codice, in `AuraGame/Source/AuraGame/`

| Cartella | Contenuto |
|---|---|
| (radice) | le classi già presenti: personaggio, controller, regole della partita |
| `Character/` | base comune dei personaggi, PlayerState, aggancio del bersaglio |
| `Abilities/` | abilità, attributi, effetti |
| `Combat/` | armi, controllo dei colpi, calcolo del danno |
| `Enemies/` | nemico, manichino, miniboss, passi dello schema a stati |
| `Data/` | forma delle righe delle tabelle |
| `UI/` | barre e schermate |
| `Tests/` | prove automatiche |

### Contenuti, in `AuraGame/Content/`

| Cartella | Contenuto |
|---|---|
| `Aura/Characters`, `Aura/Enemies`, `Aura/Weapons`, `Aura/UI`, `Aura/Input`, `Aura/Maps` | tutto ciò che creiamo noi |
| `Aura/Data` | tabelle del gioco, generate dai CSV: non si modificano a mano |
| `Esterni/<Pacchetto>` | file di altri autori, **fuori da git** (sezione 10) |
| `Characters`, `Input`, `LevelPrototyping`, `ThirdPerson` | contenuti del modello di Epic: restano dove sono |

I CSV stanno in `AuraGame/Dati/`. Gli script per l'editor stanno in `scripts/editor/`, come già oggi.

### Nomi

- Classi: parola `Aura` dopo la lettera voluta da Unreal, per esempio `AAuraEnemyCharacter`.
- Le tre classi del modello conservano il nome (`AuraGameCharacter`, `AuraGamePlayerController`, `AuraGameGameMode`). Rinominarle romperebbe i Blueprint e la prova esistente senza vantaggi. I **Blueprint** sono file dell'editor che completano una classe C++ senza scrivere codice.
- Struttura e classi in inglese, come in Unreal. Le parole del GDD restano in italiano (`Vita`, `Vigore`, `Parry`, `Chip`), e così le colonne dei CSV, perché le leggerai tu. Niente accenti nei nomi.
- Contenuti: `BP_` Blueprint, `DT_` tabella, `DA_` scheda dati, `AM_` montage, `ST_` schema a stati, `WBP_` interfaccia, `IA_` azione di input, `Lvl_` mappa.
- Prove: `Aura.<Area>.<Nome>`.

Motivo: le cartelle per argomento tengono vicino ciò che cambia insieme, e `Aura/` separa il nostro lavoro da quello di Epic. Fonte: prefissi e struttura osservati nel modello `UE/Templates/TP_ThirdPerson`; regola delle prove in `HOW_WE_WORK.md`; il resto è **[SCELTA NOSTRA]**.

## 3. Moduli C++

Un **modulo** è un blocco di codice compilato insieme. Ne usiamo **uno solo**, `AuraGame`, con le prove nella cartella `Tests`.

- Motivo: il progetto è piccolo e una compilazione completa dura circa un minuto. Più moduli aggiungerebbero collegamenti da mantenere senza un guadagno misurabile.
- Fonte: misure in `docs/ops/misure-pc.md`; proposta del piano di fase.
- Quando si cambia: se le compilazioni diventano lente, oppure se servono strumenti che vivono solo nell'editor.
- Collegamenti da aggiungere: `GameplayAbilities`, `GameplayTags`, `GameplayTasks`. Il plugin delle abilità è già acceso.

**C++ e Blueprint.** Le regole stanno in C++. I Blueprint collegano modelli, animazioni, suoni e interfaccia. Nessuna regola di combattimento vive in un Blueprint. Fonte: Prompt, "Stack tecnico".

## 4. Classi principali

Una **classe** descrive un tipo di oggetto e il suo compito.

| Classe | Compito | Fase |
|---|---|---|
| `AAuraCharacterBase` (nuova) | parte comune a giocatore e nemici: movimento, accesso alle abilità, reazioni, morte | 1.2 |
| `AAuraGameCharacter` (esiste) | giocatore: telecamera, input, schivata; deriverà dalla base comune | 1.2 |
| `AAuraGamePlayerController` (esiste) | tasti e interfaccia del singolo giocatore | 1.2 |
| `AAuraPlayerState` (nuova) | contiene il sistema di abilità del giocatore; resta quando il personaggio muore | 1.2 |
| `UAuraTargetLockComponent` (nuova) | aggancio del bersaglio, che si può spegnere | 1.2 |
| `UAuraGameplayAbility` (nuova) | base di tutte le abilità; da qui schivata, attacco, parata, finisher | 1.2 |
| `UAuraVitalsSet` (nuova) | Vita e Vigore, attuali e massimi | 1.3 |
| `UAuraWeaponData` (nuova) | scheda di un'arma: modello, animazioni, punti della lama | 1.3 |
| `UAuraMeleeTraceComponent` (nuova) | sul server, controlla che cosa tocca la lama | 1.3 |
| `UAuraDamageCalculation` (nuova) | unico posto dove si calcola un danno | 1.3 |
| `AAuraEnemyCharacter` (nuova) | nemico con le proprie abilità; ne derivano manichino e miniboss | 1.3 |
| `AAuraEnemyController` (nuova) | fa funzionare lo schema a stati | 1.5 |
| `AAuraGameGameMode` (esiste) | regole della partita, solo sul server: ordine degli scontri, ripartenza | 1.6 |
| `AAuraGameState` (nuova) | stato dell'incontro visibile a tutti: in corso, vinto, perso | 1.6 |

Motivo: giocatore e nemico condividono la stessa base e lo stesso calcolo del danno, quindi una regola si scrive e si prova una volta sola. Fonte: Piano, fase 1.5 ("stesse regole di danno del giocatore"); il resto della divisione è **[SCELTA NOSTRA]**.

## 5. Abilità, Vita e Vigore

Il **Gameplay Ability System** (GAS) è il sistema di Unreal per azioni, costi, tempi di ricarica ed effetti. Un'**abilità** è un'azione con le sue regole. Un **attributo** è un numero del personaggio, come la Vita. Un'**etichetta** (gameplay tag) è uno stato con un nome, per esempio `Stato.Stordito`.

**Scelta: GAS.** Gestisce già costi, ricariche e rete, e servirà per Mana, Chip e Ultimate. Costa di più all'inizio: usiamo solo la parte utile all'arena. Fonte: R0-001; Prompt, "Valuta Gameplay Ability System". Il plugin non è marcato sperimentale né beta (`UE/Engine/Plugins/Runtime/GameplayAbilities/GameplayAbilities.uplugin`).

**Dove vive.**
- Giocatore: nel **PlayerState**, l'oggetto che rappresenta il giocatore nella partita. Il personaggio muore e viene ricreato, il PlayerState resta. In futuro terrà anche Chip e livelli.
- Nemico: nel suo personaggio, perché quando muore non serve conservare nulla.
- Fonte: R0-001. È il consiglio della comunità; Epic non prende posizione.

**Due impostazioni da non dimenticare.**
- Unreal aggiorna in rete il PlayerState con frequenza 1 (`UE/Engine/Source/Runtime/Engine/Private/PlayerState.cpp:29`). È troppo poco per barre di Vita e Vigore: la alziamo nella fase 1.2.
- Replica degli effetti `Mixed` per il giocatore, `Minimal` per i nemici. Unreal stesso scrive che `Minimal` non va bene per i sistemi posseduti da un giocatore (`UE/Engine/Plugins/Runtime/GameplayAbilities/Source/GameplayAbilities/Public/AbilitySystemComponent.h:82-90`).

**In questa generazione: solo Vita e Vigore.** Il GDD usa "Vita" e "Vigore" per l'attributo che sale di livello. Qui ci sono solo le riserve: attuale e massima. Il massimo viene dai dati.

**Come si aggiungerà il resto, senza rifare la base:**
- **I sette attributi** (Vita, Vigore, Mente, Forza, Destrezza, Intelligenza, Spirito): un secondo gruppo, `UAuraPrimarySet`, con valori da 1 a 99. Vita massima e Vigore massimo verranno calcolati da lì invece che letti dai dati. Il Mana sarà una terza riserva. Nel codice i livelli si chiameranno `LivelloVita` e `LivelloVigore`, per non confonderli con le riserve.
- **I Chip:** una scheda dati per Chip, con le sue abilità, i suoi bonus e la sua Ultimate. Solo il Chip nello Slot 1 assegna le abilità normali.
- **Le fusioni:** una tabella di 28 righe. La coppia si cerca sempre nello stesso ordine, quindi A+B e B+A trovano la stessa riga. Il profilo è un effetto unico, non la somma dei due Chip. La Ultimate della fusione prende il posto di quella individuale. Serve il livello 5 per entrambi.
- Fonte: GDD §4 e §6; Prompt, sezioni A e C. Nessuna di queste cose si costruisce ora.

## 6. Movimento, schivata e attacchi

- **Movimento:** `CharacterMovementComponent`, il componente standard di Unreal, che gestisce già la rete. L'alternativa, Mover, in 5.9 è marcata sperimentale (`Mover.uplugin`, `IsExperimentalVersion: true`). Fonte: R0-001.
- **Azioni:** ogni schivata, attacco o finisher è un **montage**, cioè un'animazione divisa in sezioni e comandata dal codice. Può spostare il personaggio con il movimento contenuto nell'animazione (**root motion**). È l'unica strada in rete descritta dallo staff di Epic, sul forum e non nella documentazione. Fonte: R0-001. GAS ha già il passo pronto, `AbilityTask_PlayMontageAndWait`, e trasmette il montage agli altri giocatori (`AbilitySystemComponent.h:1769-1783`).
- **Combo:** un montage per combo, una sezione per colpo. Se premi il tasto dentro la finestra giusta parte la sezione successiva. L'idea delle sezioni è quella della variante Combat di Epic, che però non ha codice di rete: la leggiamo, non la copiamo.
- **Input:** Enhanced Input, con tasti che si possono cambiare. Fonte: Prompt; è già nel progetto.

**[INCERTO]** Non esiste una guida di Epic su schivata e colpi in rete. La schivata a due giocatori si prova nella 1.2, le combo nella 1.3.

## 7. Rete: che cosa decide il server

Un **client** è il computer di chi si collega. L'**host** gioca e fa anche da server.

| Cosa | Chi decide | Che cosa fa il client |
|---|---|---|
| Camminata e corsa | server, con correzione | si muove subito, senza attendere |
| Inizio di schivata, attacco, parata | server, che può rifiutare | mostra subito l'animazione |
| Vigore speso | server | può mostrare subito il costo |
| Colpo a segno e danno | solo server | aspetta l'esito |
| Parry, Equilibrio, stordimento | solo server | aspetta l'esito |
| Finisher | solo server | aspetta il via |
| Morte, vittoria, ripartenza | solo server | aspetta l'esito |
| Decisioni del nemico | solo server | vede il risultato |
| Telecamera, aggancio, suoni, scosse | ogni computer per sé | tutto; il bersaglio agganciato si comunica se serve a un'azione |

- Motivo: è richiesto dal progetto, e aggiungere la rete dopo vorrebbe dire riscrivere il combattimento. Mostrare subito l'animazione evita comandi che sembrano lenti. In GAS questa modalità si chiama `LocalPredicted`; quella solo server `ServerOnly` (`UE/.../Abilities/GameplayAbilityTypes.h:60-77`). Fonte: Prompt, "Networking server-authoritative"; Roadmap, "Principi di produzione"; R0-001.
- **Colpi misurati sull'arma.** Il server segue la lama con piccole sfere tra una posizione e la successiva. Di fabbrica i personaggi non aggiornano le ossa quando non sono disegnati a schermo (`UE/Engine/Source/Runtime/Engine/Private/Character.cpp:126`, `AlwaysTickPose`). Sul server le facciamo aggiornare sempre (`AlwaysTickPoseAndRefreshBones`). Senza questo, un nemico alle spalle dell'host potrebbe colpire nel punto sbagliato.
- **[INCERTO] Parry con ritardo.** Il server giudica la finestra quando riceve il comando. Con una connessione lenta il client è svantaggiato. In questa generazione lo accettiamo e lo misuriamo nella 1.8 con ritardo simulato. Una compensazione si aggiunge solo se serve.
- **Sistema di replica:** quello predefinito di Unreal 5.9, senza cambiarlo. **[SCELTA NOSTRA]**

### Come si prova con un host e un client

1. **A mano, nell'editor:** Play con modalità "Play as Listen Server" e 2 giocatori. Si aprono due finestre. Fonte: R0-001.
2. **Automatica:** CQTest, lo strumento di prova di Unreal, sa creare un host con client e simulare i problemi di rete (`UE/Engine/Source/Developer/CQTest/Public/Components/PIENetworkComponent.h:439-462`). **[INCERTO]** Non l'abbiamo ancora lanciato con `gioco.py verifica`, che lavora senza grafica: lo prova la fase 1.2. Se non funziona resta la prova a mano, con una lista di controlli.
3. **[INCERTO] Memoria:** con l'editor aperto restano circa 2,5 GB liberi, e Play non è ancora stato misurato (`docs/ops/misure-pc.md`). Due finestre potrebbero essere pesanti: si misura nella 1.2.

Dalla fase 1.2 ogni azione nuova si prova così prima di dirsi finita. Fonte: Piano, "Standing constraints".

## 8. Dati: i numeri in tabelle

**Regola: il CSV è l'originale.** La tabella dentro Unreal è una copia generata da uno script. Se vuoi cambiare un numero cambi il CSV e rilanci l'importazione.

| File in `AuraGame/Dati/` | Una riga per | Colonne principali | Fase |
|---|---|---|---|
| `Personaggi.csv` | giocatore, manichino, ogni nemico | Vita massima, Vigore massimo, recupero del Vigore, velocità | 1.2 |
| `Azioni.csv` | corsa, schivata, parata, parry, finisher | costo in Vigore, durata, inizio e fine della finestra, danno ridotto | 1.2 |
| `Armi.csv` | arma | portata, velocità, raggio del controllo dei colpi | 1.3 |
| `Colpi.csv` | singolo colpo di un'arma o di un nemico | tipo, ordine, danno, costo, danno all'Equilibrio, finestra di colpo, finestra di combo | 1.3 |

`Personaggi.csv` e `Azioni.csv` nascono nella 1.2 con i soli numeri di movimento. Le altre colonne arrivano con le fasi che le usano.

- Ogni riga ha la colonna `Stato`: `PROVVISORIO` o `APPROVATO`. Solo tu fai passare una riga ad `APPROVATO`.
- **Schede dati separate.** Un'arma ha anche modello e animazioni. Questi collegamenti stanno in una scheda (`DA_Spada`, `DA_Spadone`) che non contiene numeri. Così nessun valore esiste in due posti.
- **Finestre di tempo nei CSV**, in secondi a velocità normale, e non segnate dentro l'animazione. Si confrontano in git e le controlla una prova. Il difetto: cambiando animazione bisogna ricontrollarle.
- **La prova di confronto** legge i CSV e le tabelle nel gioco, e fallisce se un valore, una riga o una colonna è diversa, o se manca `Stato`. Serve perché sono segnalate importazioni fallite in silenzio.
- Le colonne hanno lo stesso nome dei campi in C++, perché Unreal le abbina per nome (`UE/Engine/Source/Runtime/Engine/Private/DataTableUtils.cpp:458-466`). L'importazione usa `FillDataTableFromCSVFile` (`UE/Engine/Source/Runtime/Engine/Classes/Kismet/DataTableFunctionLibrary.h:193`).
- I CSV stanno fuori da `Content` perché ci sia una sola strada per importarli: lo script. **[SCELTA NOSTRA]**

Fonte: R0-001; Prompt, "Regole non negoziabili"; Piano, "Dati". **[INCERTO]** L'importazione da script va provata nella prima fase che la usa.

## 9. Combattimento

### Le due armi

| | Spada | Spadone |
|---|---|---|
| Combo leggera | 4 colpi (il GDD dice 4–5 per le armi medie) | 3 colpi (il GDD dice circa 3 per le armi molto pesanti) |
| Carattere | media, finestre brevi, più mobilità | lento, più impatto, interrompe di più |
| Attacco pesante | 1 colpo | 1 colpo |

Il numero di colpi è una quantità di righe in `Colpi.csv`: passare da 4 a 5 richiede una riga e un'animazione, non codice nuovo. Il danno totale delle combo va bilanciato, così più colpi non vuol dire arma migliore. Fonte: GDD §5.1 e §7; Piano per la scelta delle due armi. Un solo attacco pesante per arma è una nostra partenza **[SCELTA NOSTRA]**.

### L'ordine delle regole quando un colpo arriva, sul server

1. Il bersaglio è valido, vivo e non già toccato da questo stesso colpo?
2. Sta facendo un **parry perfetto**? Il danno scende moltissimo ma non a zero, costa meno Vigore della parata, e se il colpo era leggero il nemico viene respinto.
3. Sta facendo una **parata normale**? Danno ridotto e costo in Vigore maggiore.
4. Altrimenti danno pieno.
5. Si toglie la Vita, poi l'Equilibrio (domanda D1). Se l'Equilibrio finisce, il bersaglio è stordito.
6. Vita a zero: morte.

La **finisher** è possibile solo su un nemico stordito o con pochissima Vita. Ce ne sono almeno due e la stessa non si ripete due volte di fila. Fonte: GDD §5.2 e §5.3; Prompt, sezione B; Piano, fase 1.4.

Il calcolo è una funzione che riceve numeri e restituisce numeri, quindi si prova senza aprire una mappa.

## 10. Segnaposto: origine e licenza

Un **segnaposto** è un file provvisorio. Il repository è pubblico, per tua scelta: i file di altri autori non ci entrano se la licenza vieta di ridistribuirli.

| Segnaposto | Origine | Licenza | In git? |
|---|---|---|---|
| Manichini Manny e Quinn, camminata, corsa, salto, morte | modello Third Person di Unreal 5.9 | "Examples" di Epic, ridistribuibili **[INCERTO]** | sì, già presenti |
| `MM_Dash` per la schivata; `MM_Attack_01-03` e `MM_ChargedAttack` per i primi colpi | stesso modello (sono colpi a mani nude) | come sopra | sì, già presenti |
| Forme semplici della mappa (`LevelPrototyping`) | stesso modello | come sopra | sì, già presenti |
| Spada e spadone | forme semplici fatte da noi | nostra | sì |
| Animazioni di spada e spadone | Fab, da scegliere | da leggere prima di scaricare | **no** |
| Parata, parry, stordimento, finisher | Fab o Mixamo, da scegliere | da leggere prima di scaricare | **no** |
| Suoni di spada | OpenGameArt, due raccolte indicate come CC0 (uso libero) | da ricontrollare sulla pagina | solo se CC0 confermata |

- **[INCERTO] Licenza di Epic.** Il testo letto chiama "Examples" i contenuti delle cartelle Samples e Templates e permette di distribuirli. I manichini sono proprio in `UE/Templates/TemplateResources/High/Characters/Content/Mannequins`. Abbiamo però letto una copia senza data, non la pagina ufficiale. Fonte: R1.1-007.
- **Nessun pacchetto verificato copre tutto.** Se manca un'animazione se ne usa una simile, dichiarata. Fonte: R0-002.
- I pacchetti originali vanno in `AuraGame/_Scaricati/`, già escluso da git. I file importati o adattati vanno in `Content/Esterni/`, **da escludere da git prima della prima importazione**.
- L'elenco vero, con indirizzo, licenza e data, sarà `docs/architettura/SEGNAPOSTO.md` e nasce con il primo file scaricato.
- Conseguenza: chi scarica il repository non ha quelle animazioni, e GitHub non ne è una copia di sicurezza. Le prove sui numeri non devono dipendere da questi file.

## 11. Nemici

Uno **State Tree** è lo schema a stati di Unreal: ogni stato dice che cosa fare e quando passare al successivo.

```
 ATTESA -> INSEGUIMENTO -> ATTACCO (gesto di avviso, colpo) -> RECUPERO
                ^                                                 |
                +-------------------------------------------------+
 Da ogni stato:  STORDITO -> torna a INSEGUIMENTO
                 MORTO (fine)
```

- **Scelta: State Tree.** Mostra gli stati in modo esplicito, come chiede il Prompt, ed è ciò che Epic usa per il nemico della variante Combat (`UE/Templates/TP_ThirdPerson/Source/TP_ThirdPerson/Variant_Combat/AI/CombatAIController.cpp`). I plugin `StateTree` e `GameplayStateTree` non sono marcati beta. L'alternativa, Behavior Tree, è ammessa dal Prompt.
- **Divisione dei compiti.** Lo schema decide *che cosa* fare. L'azione è un'abilità, con le stesse regole del giocatore.
- **Solo sul server.** Unreal non crea il controller del nemico sui client (`UE/Engine/Source/Runtime/Engine/Private/Pawn.cpp:385-390`).
- **Reazioni.** Parry, stordimento e morte arrivano allo schema come eventi con un'etichetta (`SendStateTreeEvent`, `UE/Engine/Plugins/Runtime/GameplayStateTree/Source/GameplayStateTreeModule/Public/Components/StateTreeComponent.h:121`).
- **Attacchi leggibili.** Ogni attacco ha un gesto di avviso, con durata nei dati. Almeno uno è leggero, da respingere con il parry.
- **Miniboss (1.6).** Stessa classe, dati propri, colpi più lenti e pesanti, più resistenza allo stordimento, un secondo gruppo di stati a metà Vita.
- **[INCERTO] Chi disegna lo schema.** I passi si scrivono in C++. Non sappiamo se uno script può comporre lo schema nell'editor. La fase 1.5 lo prova per prima cosa; altrimenti diventa un passo guidato per te.

## 12. Fasi e che cosa resta fuori

| Fase | Che cosa costruisce di questa architettura |
|---|---|
| 1.2 Movimento | base dei personaggi, corsa, schivata, telecamera, aggancio, tasti; PlayerState e scheletro delle abilità (scelta S3); primi CSV; prima prova con host e client |
| 1.3 Attacco | Vita, Vigore, armi, combo, colpi e danno sul server, manichino, barre, prova di confronto dei dati |
| 1.4 Difesa | parata, parry, Equilibrio, stordimento, finisher, reazioni e morte |
| 1.5 Nemico | State Tree, inseguimento, attacchi leggibili, sconfitta semplice |
| 1.6 Miniboss | miniboss, arena, ordine degli scontri, vittoria, sconfitta, ripartenza |
| 1.7 Feedback | pausa sull'impatto, scosse, suoni, effetti: uno strato alla volta, ognuno con interruttore |
| 1.8 Verifica | partite di prova, regolazione dei numeri, rete con ritardo e due client, versione fuori dall'editor |

**Resta fuori da questa generazione:** Mana, magie e abilità attive; gli altri attributi, esperienza e livelli; recupero dell'esperienza dopo la morte; salvataggi e checkpoint; Chip, Ultimate e fusioni; altre armi, armature, potenziamenti, monete e drop; altri nemici e boss; storia e mondi; sessioni online, inviti e progressione condivisa; grafica, animazioni e suoni originali. Fonte: Piano, "Cosa resta fuori".

## 13. Che cosa devi decidere

### Scelte che costano se cambiate dopo

- **S1. Sistema di abilità di Unreal, nel PlayerState per te e nel personaggio per i nemici.** Cambiarlo dopo la 1.3 vuol dire riscrivere tutte le azioni. L'alternativa è un sistema nostro, più semplice oggi ma da estendere per Chip e rete. *Consiglio: sì.*
- **S2. Il server decide tutto il combattimento, il client mostra subito solo l'animazione.** Cambiarlo dopo vuol dire riscrivere il combattimento. *Consiglio: sì.*
- **S3. Anticipare lo scheletro delle abilità dalla fase 1.3 alla 1.2.** Il piano mette la schivata nella 1.2 e la base delle abilità nella 1.3: la schivata andrebbe scritta due volte. Nella 1.2 entrerebbe solo lo scheletro, senza Vita e Vigore. La 1.2 diventa un po' più lunga. *Consiglio: sì.*
- **S4. I CSV sono l'originale di tutti i numeri.** Cambiarlo dopo vuol dire spostare ogni valore e rifare le prove. *Consiglio: sì.*
- **S5. State Tree per i nemici.** Cambiarlo dopo la 1.5 vuol dire rifare nemico e miniboss. Il rischio è che lo schema vada composto a mano nell'editor, con una guida. *Consiglio: sì.*
- **S6. File scaricati fuori da git, con una copia tua.** Il repository è pubblico. Serve che tu copi ogni tanto `_Scaricati` e `Content/Esterni` su un disco esterno o in uno spazio privato. *Consiglio: sì.*

### Punti in cui il GDD non basta

- **D1. Equilibrio.** Il GDD prevede nemici stordibili e armi che interrompono, ma non dice che cosa provoca lo stordimento. Il Prompt lo ammette "se necessario". Propongo un valore nascosto, l'Equilibrio: i colpi e il parry lo abbassano, a zero il nemico è stordito. Non è un ottavo attributo e non sale di livello. Starebbe in un gruppo separato, aggiunto nella 1.4. *Consiglio: sì.*
- **D2. Sconfitta nell'arena.** Il GDD fa tornare al checkpoint chi muore, senza uccidere gli altri. L'arena non ha checkpoint. Propongo: da solo, l'incontro ricomincia; in due, chi muore torna al punto di partenza e l'incontro ricomincia solo se siete a terra entrambi. *Consiglio: sì.*

### Domande che possono aspettare la loro fase

Costano poco e si decidono provando, quindi non bloccano l'approvazione:
- il salto del modello resta? Il GDD non lo nomina (1.2);
- la schivata rende invulnerabili per un attimo? Il GDD non lo dice (1.3);
- che cosa succede a Vigore zero, soprattutto mentre pari (1.3 e 1.4);
- due giocatori possono ferirsi tra loro (1.3);
- prima della fusione, il Chip nello Slot 2 dà il suo bonus passivo? (quando arriveranno i Chip).

### Differenze già decise

- La Roadmap parla di "2–3 armi": il piano approvato ne prevede due, come la sezione "Priorità del primo prototipo".
- Unreal 5.9.0 invece della 5.8.4, e repository pubblico invece che privato: decisioni tue, già registrate.
