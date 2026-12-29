# Phase 1.1 — Officina: crea il progetto Unreal vuoto, lo compila e prova con un comando, fissa l'architettura        (implements GENERATION_PLAN.md phase 1.1)
Milestone: il progetto Unreal vuoto si compila e si apre sul PC di Vasile, il solo comando `python scripts/gioco.py verifica` compila ed esegue un primo test automatico con esito verde, tutto è salvato in git con una copia privata fuori dal PC, e Vasile ha approvato il documento di architettura.
Approved: 2026-12-29   Planner: claude-sonnet-5-6/medium   Plan-hash: 64cf60fca0244d617adc00a135daadc110c203b90b211119164ea2ddeaf04ce1

## Context

**Unreal è già installato: non si installa nulla.** Il primo controllo aveva cercato solo in `C:/Program Files`. Vasile aveva ragione. Trovato su disco il 2026-12-29:
- Launcher 0.139.0 in `C:/Users/zanto/AppData/Local/Epic Games/Launcher`, in esecuzione.
- Unreal **5.9.0** (CL 61469031) in `C:/Users/zanto/Epic Games/UE_5.9`, unica versione installata. Fonte: `Engine/Build/Build.version` e la chiave di registro `HKCU/SOFTWARE/Epic Games/Unreal Engine/Builds`. `LauncherInstalled.dat` non esiste con questo Launcher: non usarlo come prova.
- I log di UnrealBuildTool mostrano 12 compilazioni `Result: Succeeded` su questo PC.

**Il compilatore è già quello giusto: Visual Studio non va aggiornato.** La cartella si chiama `14.50.35717`, ma il compilatore dentro è il **14.50.35741** (riga `Using Visual Studio 14.50.35741 toolchain` nei log). Epic vieta le versioni fino a 14.50.35722 e tutta la serie 14.51 (`Engine/Config/Windows/Windows_SDK.json`). Unreal ha scelto da solo la 14.50 anche se c'è la 14.52.37025. SDK di Windows 10.0.26100.0, come chiede Epic. Unreal 5.9 porta con sé il suo .NET 10 (`Engine/Binaries/ThirdParty/DotNet/10.0`): non serve aggiungerlo.

**Versione.** Il piano di generazione dice 5.8.4, scelto quando Unreal sembrava assente. Questo piano usa la 5.9 già presente; vedi `## Developer decides`.

**PC.** Disco C: 99 GB liberi. Memoria 16 GB, circa 5 GB liberi con l'editor chiuso il 2026-12-29: è il limite più stretto. Epic ne consiglia 32 (R0-003).

**Chi scrive il codice.** Regola di Vasile, parole sue: "non voglio che usi MAI gli agenti di claude per fare coding". Quindi:
- ogni modifica a codice, script, file di configurazione del progetto e test la fa un coder esterno: `opencode-go/qwen38-flash`; se fallisce, `opencode-go/qwen38-max`;
- mai `pa-coder`, mai `coder: in-house`, mai codice scritto dall'esperto, nemmeno come ripiego. Se falliscono entrambi i modelli il compito è `blocked` e decide Vasile;
- l'esperto può leggere, lanciare compilazioni e prove, scrivere guide e documenti in italiano, e passare gli errori al coder;
- gli alias non accettano il punto: per questo `qwen38-flash` e `qwen38-max`, collegati ai modelli `qwen3.8-flash` e `qwen3.8-max`. La configurazione oggi non esiste: T1 la controlla prima di ogni compito di codice.

**Coder esterni e cartelle.** Un coder esterno legge solo il progetto e le cartelle di sistema. Per leggere i file di Unreal serve il permesso di Vasile sulla cartella `C:/Users/zanto/Epic Games/UE_5.9` (vedi `## Developer decides`). Unreal, quando compila, scrive anche fuori dal progetto (`AppData/Local/UnrealBuildTool`, `Engine/Intermediate`): se il guardiano rifiuta il comando al coder, lo lancia l'esperto e gli passa l'esito.

**Cartelle nuove del repository.** `AuraGame/` il progetto Unreal (`AuraGame/AuraGame.uproject`, modulo `AuraGame`, prefisso delle classi `Aura`; "Aura" è un nome di lavoro, il GDD §12 lascia aperto il nome ufficiale) · `scripts/` i comandi del gioco · `docs/ops/` ambiente e misure · `docs/guide/` guide per Vasile · `docs/architettura/`. `tools/` appartiene a Project Architect: niente del gioco lì dentro.

**Fatti utili.**
- Il modello C++ "Third Person" porta sempre il codice e i contenuti di tutte le varianti (`Variant_Combat`, `Variant_Platforming`, `Variant_SideScrolling`), anche scegliendo "None": T4 li toglie. Il modello originale resta in `UE_5.9/Templates/TP_ThirdPerson` per leggerlo.
- La variante Combat non contiene codice di rete: zero occorrenze di `Replicat`, `HasAuthority`, `Server` nei suoi sorgenti. Si legge, non si copia. Usa State Tree per il nemico.
- Il modello parte con grafica pesante: Lumen e ombre virtuali accese in `Config/DefaultEngine.ini`.
- Il plugin Unreal MCP (`ModelContextProtocol`) in 5.9 è acceso di fabbrica. Il piano di generazione lo vuole acceso solo quando serve: T4 lo spegne nel progetto.
- La compilazione da riga di comando vuole l'editor chiuso. Gli agenti non chiudono mai un editor aperto da Vasile: se è aperto si fermano e lo dicono. Chiudono solo quello che hanno aperto loro, per numero di processo.
- Sul PC ci sono altri progetti Unreal di Vasile (in `Documents/Unreal Projects`, `VoloScope` e altri): non si toccano.
- Il ramo di git è `master`; non c'è ancora un repository remoto; Git LFS 3.8.1 è installato.

## Rationale

- **Verifica invece di installazione.** Reinstallare costerebbe decine di GB e non porterebbe nulla. T1 ricontrolla i fatti e li scrive.
- **5.9 e non 5.8.4.** È già installata e compila. Una seconda versione occuperebbe forse 55 GB o più dei 99 liberi. Contro: è la prima uscita e non ha ancora correzioni. Il progetto è vuoto, quindi il rischio oggi è basso. Una volta creato il progetto in 5.9 non si torna indietro senza rifarlo: per questo si decide prima di T1.
- **Il progetto lo crea Vasile dalla finestra di Unreal.** È l'unica strada descritta da Epic (R1.1-006) e bastano pochi clic guidati. Copiare il modello a mano è possibile ma non documentato.
- **Un solo stop all'inizio.** T1 raccoglie le due cose che solo Vasile può fare prima del codice: collegare OpenCode Go e creare il progetto.
- **Le regole di git prima del primo salvataggio.** Un file binario salvato fuori da Git LFS resta nella storia per sempre.
- **Uno script Python e non un file .bat.** Python è già fissato sul PC; lo script deve leggere il rapporto dei test e il registro, cosa scomoda in un .bat. Per Vasile c'è un file `Verifica.bat` da cliccare che lo lancia.
- **Architettura dopo le prove.** Così il documento si basa su comandi e misure veri, non su supposizioni.
- **Copia fuori dal PC per ultima.** Contiene tutto, compreso il documento approvato, e chiede a Vasile un solo invio.

## Interfaces

`UE` = `C:/Users/zanto/Epic Games/UE_5.9`. Letto dai file di Unreal 5.9 su questo PC; il resto viene dai rapporti citati.

- Compilazione: `"UE/Engine/Build/BatchFiles/Build.bat" AuraGameEditor Win64 Development -Project="<repo>/AuraGame/AuraGame.uproject" -WaitMutex`. I primi tre argomenti (nome, piattaforma, configurazione) sono descritti in `Build.bat:9-13`, gli altri passano a UnrealBuildTool; `Build.bat` restituisce il suo codice di uscita. La forma `-Project=` con `-WaitMutex` non è confermata da Epic (R1.1-005): T3 la prova.
- Scelta del compilatore: chiave `CompilerVersion` nella sezione `[/Script/WindowsTargetPlatform.WindowsTargetSettings]` di `Config/DefaultEngine.ini`, oppure `-CompilerVersion=` (`UE/Engine/Source/Programs/UnrealBuildTool/Platform/Windows/UEBuildWindows.cs:395-398`).
- Regole di compilazione del modello 5.9: `DefaultBuildSettings = BuildSettingsVersion.V8; IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_9;` (`UE/Templates/TP_ThirdPerson/Source/TP_ThirdPerson.Target.cs`).
- Prove: `"UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "<uproject>" -ExecCmds="Automation RunTests <filtro>;Quit" -unattended -nullrhi -nosplash -nopause -ReportExportPath="<cartella>" -log`. Epic scrive `RunTest`, i forum `RunTests` (R1.1-005): T3 usa la forma che funziona.
- Codice di uscita delle prove: `0` se tutto è verde, `-1` se c'è un errore; riga `**** TEST COMPLETE. EXIT CODE: %d ****` (`UE/Engine/Source/Developer/AutomationController/Private/AutomationCommandline.cpp:494-501`). Zero prove trovate è un errore, `No automation tests matched`, salvo `bAllowZeroTestResults` (`:345-356`).
- Rapporto: `<cartella>/index.json` (`AutomationControllerManager.cpp:747`), con i campi `Succeeded`, `SucceededWithWarnings`, `Failed`, `NotRun`, `InProcess` (`UE/Engine/Source/Developer/AutomationController/Public/AutomatedTestResults.h:181-193`) e per ogni prova `TestDisplayName`, `FullTestPath`, `State` (`:73-82`). Maiuscole e minuscole nel JSON da controllare sul file vero.
- Test: `IMPLEMENT_SIMPLE_AUTOMATION_TEST( TClass, PrettyName, TFlags )` (`UE/Engine/Source/Runtime/Core/Public/Misc/AutomationTest.h:4777`), flag `EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter` (`:90`), corpo `bool F<Nome>::RunTest(const FString& Parameters)`, dentro `#if WITH_DEV_AUTOMATION_TESTS`.
- Python nell'editor: `UnrealEditor-Cmd.exe "<uproject>" -run=pythonscript -script="<file.py>"`; restituisce `0` se lo script va bene e `-1` con `Python script executed with errors` se fallisce (`UE/Engine/Plugins/Experimental/PythonScriptPlugin/Source/PythonScriptPlugin/Private/PythonScriptCommandlet.cpp:36-77`). In alternativa, con l'editor completo: `-ExecutePythonScript="<file.py>"` (R1.1-006).
- Plugin, nomi per il `.uproject`: `PythonScriptPlugin`, `EditorScriptingUtilities`, `GameplayAbilities` (tutti spenti di fabbrica), `ModelContextProtocol` e `AllToolsets` (accesi di fabbrica), `StateTree`, `GameplayStateTree`, `CQTest`.
- Comando nuovo, creato da T3: `python scripts/gioco.py compila | prova [filtro] | verifica`; `verifica` = compila + prova con filtro `Aura`. Esce con `0` solo se tutto è verde. `python` è quello indicato in `HOW_WE_WORK.md`.

## Cookbook

Vuoto: nessuna voce su Unreal. Le tecniche nuove (comando di prova, script Python nell'editor) si aggiungono con `tools/cookbook_add.sh`.

## Research

- R0-001: abilità, rete, prove automatiche, git per Unreal.
- R0-002: modello di partenza e licenze.
- R0-003: versioni, compilatore, memoria, collegamento con l'editor. La parte sull'installazione è superata dai fatti nel `## Context`.
- R0-004: OpenCode Go con Claude Code (indirizzo, modelli, limiti di uso).
- R1.1-005: compilazione, compilatore e prove da riga di comando.
- R1.1-006: Python nell'editor, collegamento MCP, creazione del progetto, Git LFS e copia esterna.

## Developer decides

- **Versione di Unreal.** Consiglio: usare la 5.9 già installata al posto della 5.8.4. Approvare questo piano vuol dire approvare la 5.9; il piano di generazione va aggiornato di conseguenza.
- **Permesso di lettura per i coder esterni sulla cartella di Unreal** (`C:/Users/zanto/Epic Games/UE_5.9`). Consiglio: sì, solo quella cartella. Senza, non possono leggere il codice di Unreal e sbagliano di più.
- **Dove tenere la copia fuori dal PC.** Consiglio: un repository **privato** su GitHub. Gratis fino a 10 GB di file grandi e 10 GB di traffico al mese; il progetto vuoto ci sta. Deve essere privato per le licenze dei pacchetti di Epic e di altri autori.

## Triage

- (none)

## Tasks

- T1 | done | title: Controlli: verifica Unreal, compilatore e coder esterni, poi guida Vasile a creare il progetto | coder: none | review: yes | files: docs/ops/ambiente.md, docs/ops/INDEX.md, docs/guide/01-crea-il-progetto.md, HOW_WE_WORK.md | done-when: `docs/ops/ambiente.md` riporta versione e percorso di Unreal, compilatore, SDK, disco e memoria letti sul PC in questo compito; `python tools/pa_ext.py check` dà `ok` per qwen38-flash e qwen38-max della configurazione opencode-go; esiste `AuraGame/AuraGame.uproject` creato da Vasile, con `EngineAssociation` 5.9
  Prima verifica, poi agisci: se Unreal 5.9 non è più nel percorso indicato o c'è un'altra versione, fermati con una domanda; non far installare nulla di propria iniziativa. Nessun codice in questo compito.
  Coder esterni: la configurazione la fanno Vasile e Claude fuori da questo compito (la chiave non passa mai dalla chat). Se manca, dillo nello stop come prima cosa. Controlla anche `python tools/pa_ext.py set --show`: coder predefinito `opencode-go/qwen38-flash`, ripiego `opencode-go/qwen38-max`, mai `in-house`, e la cartella di Unreal permessa se Vasile ha detto sì.
  Guida per Vasile, in italiano semplice, un passo alla volta con ciò che deve vedere: Launcher > Unreal 5.9 > nuovo progetto > Games > Third Person, C++, variante None, senza Starter Content; posizione `C:/Users/zanto/aura`, nome `AuraGame`; aspettare la prima compilazione, premere Play, muovere il personaggio, chiudere l'editor. I nomi dei pulsanti vanno presentati come "simile a" se non sono verificati.
  Lo stop chiede a Vasile due cose: coder esterni collegati e progetto creato. Alla ripresa ricontrolla entrambe sul disco. Ricerca: R0-003, R0-004, R1.1-006.
- T2 | done | title: Regole git: file di Unreal in Git LFS, cartelle temporanee escluse, primo salvataggio del progetto | coder: opencode-go/qwen38-flash | deps: T1 | files: .gitattributes, .gitignore, AuraGame/ | verify: git lfs ls-files | done-when: `.uasset` e `.umap` risultano in `git lfs ls-files`; `Binaries`, `Intermediate`, `Saved`, `DerivedDataCache` e i file di Visual Studio generati sono esclusi; il progetto appena creato è salvato in git e `git status` è pulito
  note: coder esterno, lavoro breve e facile da controllare.
  Ordine: prima `git lfs install --local` e le regole, controllate con `git check-attr filter`, poi il progetto. In LFS anche fbx, png, wav e simili. Aggiungi una riga in `.gitignore` per una cartella di pacchetti scaricati, `AuraGame/_Scaricati/`. Le regole esistenti di Project Architect nel `.gitignore` restano. Ricerca: R0-001, R1.1-006.
- T3 | done | title: Comando unico: compila il progetto, esegue il primo test e fallisce quando deve | coder: opencode-go/qwen38-flash | deps: T2 | files: scripts/gioco.py, Verifica.bat, AuraGame/Source/AuraGame/Tests/AuraBaseTest.cpp, HOW_WE_WORK.md | verify: python scripts/gioco.py verifica | done-when: `python scripts/gioco.py verifica` esce con 0 e stampa quante prove sono passate; esce con un codice diverso da 0 in tre casi provati davvero: errore di compilazione, test sbagliato apposta, filtro che non trova prove
  note: coder esterno, risultato verificabile da solo con i quattro casi.
  Il comando: controlla che l'editor non sia aperto sul progetto e, se lo è, si ferma con un messaggio chiaro senza chiuderlo; compila; legge nel registro la riga del compilatore e si ferma se non è 14.50; esegue le prove; verde solo se codice di uscita 0, `index.json` presente e nuovo, almeno una prova riuscita e zero fallite. Trova Unreal dalla chiave di registro `Builds`, non da un percorso scritto a mano. Messaggi in italiano, registri in `AuraGame/Saved/`. Ha un tempo massimo, così non resta appeso.
  Il primo test controlla qualcosa di vero ma piccolo, per esempio che il modulo sia caricato e che la classe del personaggio esista; nome `Aura.Base.…`. I tre casi negativi sono prove temporanee e non restano nel codice; le loro uscite vanno nel riassunto. Scrivi i comandi veri nella sezione Build / run / test della scheda `HOW_WE_WORK.md`. Ricerca: R1.1-005, R0-001.
- T4 | done | title: Progetto leggero: toglie le varianti inutili, accende i plugin necessari, alleggerisce la grafica | coder: opencode-go/qwen38-flash | deps: T3 | files: AuraGame/AuraGame.uproject, AuraGame/Config/DefaultEngine.ini, AuraGame/Source/AuraGame/ | verify: python scripts/gioco.py verifica | done-when: nessun file `Variant_*` resta in codice e contenuti e nessun riferimento punta a loro; `GameplayAbilities`, `PythonScriptPlugin` ed `EditorScriptingUtilities` sono accesi e `ModelContextProtocol` è spento; Lumen e ombre virtuali sono spenti; `verifica` è verde e la mappa di partenza si carica senza errori nel registro
  note: coder esterno, modifiche meccaniche con controllo automatico.
  Contenuti: togli anche `Content/Variant_*` e le parti legate in `__ExternalActors__` e `__ExternalObjects__`, solo quelle delle varianti. Tieni `Lvl_ThirdPerson` e il personaggio base. Rimuovi dal `Build.cs` percorsi e moduli non più usati; `StateTree` e `GameplayStateTree` restano, servono al nemico della fase 1.5. Fissa il compilatore 14.50 con `CompilerVersion` in `DefaultEngine.ini` se la prova conferma che il valore funziona; altrimenti resta il controllo di T3. I vecchi valori grafici restano in un commento. Ricerca: R0-002, R0-003, R1.1-005.
- T5 | done | title: Comando dell'editor: uno script Python crea, salva e ricontrolla una mappa di prova semplice | coder: opencode-go/qwen38-flash | deps: T4 | files: scripts/editor/crea_mappa_prova.py, scripts/gioco.py, AuraGame/Content/Aura/Maps/, docs/ops/editor-da-script.md | verify: python scripts/gioco.py script scripts/editor/crea_mappa_prova.py | done-when: un comando crea `/Game/Aura/Maps/Lvl_Prova` con pavimento, luce e punto di partenza; un secondo avvio separato la riapre e trova gli stessi oggetti; uno script sbagliato apposta fa fallire il comando; `docs/ops/editor-da-script.md` elenca che cosa funziona da script e che cosa resta a Vasile
  note: coder esterno; il risultato si controlla riaprendo la mappa.
  Prova prima `-run=pythonscript`; se non riesce a salvare la mappa, `-ExecutePythonScript` con l'editor completo. Rilanciare lo script deve dare lo stesso risultato, senza doppioni. Aggiungi a `gioco.py` il sottocomando `script <file.py>`. Collegamento Unreal MCP: non è una condizione e gli agenti non hanno lo strumento; nel documento basta scrivere come si accende e che resta solo sul PC locale, porta 8000. La mappa serve anche alla fase 1.2. Salva in git prima di ogni modifica fatta da script. Ricerca: R1.1-006.
- T6 | done | title: Misure: memoria, disco e tempi con l'editor aperto e durante la compilazione | coder: none | deps: T5 | files: docs/ops/misure-pc.md | done-when: `docs/ops/misure-pc.md` riporta, letti sul PC, la memoria usata e libera con l'editor aperto su `Lvl_Prova`, il picco durante una compilazione completa, i tempi di compilazione e prova, lo spazio di progetto e cache, e una conclusione: 16 GB bastano oppure no, con i numeri
  Nessun codice: comandi di lettura di Windows e avvii già pronti. Due misure per valore. Compilazione completa = dopo aver cancellato solo `Binaries` e `Intermediate` del progetto, mai file di Unreal. L'esperto chiude solo l'editor aperto da lui. Se la memoria libera scende sotto 1 GB o Windows rallenta molto, è un problema da riportare a Vasile con un consiglio, senza acquisti. Ricerca: R0-003.
- T7 | done | title: Architettura: documento con cartelle, classi, abilità, rete, dati e nemici da approvare | coder: none | review: yes | deps: T6 | files: docs/architettura/ARCHITETTURA.md, HOW_WE_WORK.md | reads: T3, T4, T5, T6 | done-when: `docs/architettura/ARCHITETTURA.md` copre tutti i punti elencati sotto, ogni scelta ha un motivo e una fonte, le parti incerte sono segnate, e Vasile l'ha approvato
  Contenuto: cartelle di codice e contenuti e regole per i nomi; moduli C++ (proposta: uno solo per il gioco, le prove nella cartella `Tests`); classi principali con il loro compito, senza codice; abilità con Gameplay Ability System, per il giocatore nel PlayerState e per i nemici nel personaggio; solo Vita e Vigore in questa generazione, e come si aggiungono poi gli altri attributi, i Chip e le fusioni; movimento con CharacterMovementComponent e attacchi con animazioni montage; che cosa decide il server e come si prova con un host e un client; numeri in tabelle da file CSV, segnati come provvisori, con un test che confronta gioco e file; nemici con State Tree; dati di arma per spada e spadone; elenco dei segnaposto con origine e licenza; che cosa fa ogni fase da 1.2 a 1.8; che cosa resta fuori.
  Il GDD è la fonte di verità: `docs/design/GDD_Action_RPG_Soulslike.md` §4, §5, §6, §7, §9, e `docs/design/Prompt_Tecnico_Unreal_Engine_5.md`. Ogni differenza da questi documenti è una domanda per Vasile, mai una scelta silenziosa. Scritto per un principiante: in testa una pagina con l'essenziale e uno schema, i dettagli dopo; ogni parola tecnica spiegata la prima volta. Lo stop presenta solo le scelte che costano se cambiate dopo, ognuna con un consiglio. Ricerca: R0-001, R0-002; per State Tree nessun rapporto, solo il codice della variante Combat: l'esperto fa una ricerca breve se serve.
- T8 | next | title: Copia esterna: repository privato su GitHub, creato e aggiornato da Vasile con una guida | coder: none | review: yes | deps: T7 | files: docs/guide/02-copia-su-github.md, docs/ops/ambiente.md | verify: git ls-remote origin | done-when: Vasile ha creato il repository privato e inviato tutto; `git ls-remote origin` mostra lo stesso commit di `master` sul PC; il repository risulta privato; una copia riscaricata in `.run/1.1/` contiene i file grandi veri di Unreal e non solo i puntatori, e poi viene cancellata
  Gli agenti non inviano mai: il comando di invio lo lancia Vasile. La guida spiega: creare l'account o entrare, nuovo repository privato e vuoto, collegarlo, inviare, controllare sulla pagina; come ripetere l'invio dopo ogni fase; che cosa fare se compare un errore di spazio. Prima dello stop controlla che nella storia non ci siano chiavi o password e quanto pesano i file LFS. Se Vasile sceglie un altro servizio, adatta la guida. Ricerca: R1.1-006.
- T9 | title: Phase cleanup: sposta ciò che serve ancora da .run/1.1/ al suo posto nel repository | coder: none | deps: T8 | verify: python scripts/gioco.py verifica | done-when: ciò che il progetto usa ancora da `.run/1.1/` è al suo posto nel repository, nessun file salvato in git punta a `.run/`, la scheda `HOW_WE_WORK.md` ha i comandi, i percorsi e le versioni veri, e `verifica` è verde sull'ultimo commit
  Prepara per Vasile il riepilogo di consegna in italiano semplice: requisiti coperti, file creati, come avviare, prove fatte con i risultati, limiti noti, che cosa funziona davvero. Ricordagli di ripetere l'invio a GitHub dopo la chiusura. Nessun rapporto di ricerca copre questo compito.

## Risks

- **I coder esterni non sono pronti o non bastano.** Nessuno ha ancora provato OpenCode Go con questo progetto. Segnale: `pa_ext.py check` non dà `ok`, o entrambi i modelli falliscono un compito. Il compito si ferma e decide Vasile; nessun agente di Claude scrive codice al loro posto.
- **Limiti dell'abbonamento OpenCode Go.** L'uso è limitato per finestre di 5 ore e per settimana (R0-004). Segnale: errori di limite. Si aspetta la finestra successiva.
- **Il guardiano rifiuta i comandi di Unreal ai coder esterni**, perché scrivono fuori dal progetto. Segnale: rifiuti nel rapporto. Compila l'esperto; il permesso stabile lo dà solo Vasile.
- **Memoria.** 16 GB, con circa 5 liberi prima di aprire l'editor. Segnale: la compilazione muore o il PC si blocca. Prima mossa: meno compilazioni in parallelo e altri programmi chiusi. T6 porta i numeri.
- **Unreal 5.9.0 è una prima uscita.** Segnale: un errore del motore e non del nostro codice. Si scrive l'errore esatto e si cerca una correzione 5.9.1. Il Launcher può proporre aggiornamenti: a metà fase non si accettano senza dirlo a Claude.
- **Le prove da riga di comando si comportano in modo diverso dal codice letto.** Per questo T3 prova apposta i tre casi di errore.
- **Togliere le varianti rompe riferimenti nascosti.** Segnale: errori di caricamento nel registro. Il primo salvataggio di T2 permette di tornare indietro.
- **Spazio su GitHub.** Ogni nuova versione di un file grande conta per intero (R1.1-006). Per ora i file sono pochi; il controllo si ripete quando arrivano animazioni e modelli.

## Changes
- 2026-12-29 router: Developer chose the coder model: every task naming coder opencode-go/qwen38-flash (T2-T5) uses opencode-go/deepseek instead; fallback stays opencode-go/qwen38-max. Never in-house.
- 2026-12-29 router: Developer keeps the off-PC copy https://github.com/zanzella/auraGame PUBLIC (told the risks). Replaces the plan's private-repo requirement. Never commit third-party assets whose licence forbids public redistribution: exclude them or stop and ask.
- 2026-12-29 router: T1 next -> done
- 2026-12-29 router: T2 next -> done
- 2026-12-29 router: T3 next -> done
- 2026-12-29 router: T4 next -> done
- 2026-12-29 router: T5 next -> done
- 2026-12-29 router: T6 next -> done
- 2026-12-29 router: T7 next -> done
- 2026-12-29 router: T7: architecture approved by Vasile, all 8 choices (S1-S6, D1, D2); ability system skeleton moves from phase 1.3 to 1.2 (S3)
- 2026-12-29 router: T8: the repository stays public by Vasile's choice (R8); the done-when's private check becomes a check that it is public
