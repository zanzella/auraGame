# Ambiente di sviluppo

Letto sul PC il 2026-12-29 (T1). Disco e memoria riletti alle 19:51.

## Versioni fissate
- Unreal **5.9.0**, CL 61469031, ramo `++UE5+Release-5.9`: `C:/Users/zanto/Epic Games/UE_5.9`.
  Fonte: `Engine/Build/Build.version`; registro `HKCU/SOFTWARE/Epic Games/Unreal Engine/Builds`, valore `5.9`. Unica versione in quella cartella e nel registro.
- Compilatore MSVC **14.50.35741** (`cl.exe` 19.50.35741.0): `C:/Program Files/Microsoft Visual Studio/18/Community/VC/Tools/MSVC/14.50.35717`.
  La cartella porta un numero più vecchio del compilatore che contiene: vale la versione di `cl.exe`.
  I log di UnrealBuildTool riportano `Using Visual Studio 14.50.35741 toolchain`.
- Epic vieta 14.50 fino a 14.50.35722 e tutta la 14.51 (`Engine/Config/Windows/Windows_SDK.json`): 14.50.35741 è ammesso.
- È installato anche MSVC 14.52.37025 (`cl.exe` 19.52.37032.0): fuori dalle versioni preferite da Epic; nei log letti Unreal ha usato la 14.50.
- SDK di Windows **10.0.26100.0**: `C:/Program Files (x86)/Windows Kits/10`. È la `MainVersion` di Epic.
- Git LFS 3.8.1.

## PC
- Windows 11 Home 10.0.26300; i5-12600K (10 core, 16 thread); NVIDIA GeForce RTX 3060.
- Disco C: 106477182976 byte liberi (99 GiB).
  Dopo la creazione del progetto: 98195566592 byte liberi (91 GiB), con l'editor aperto.
- Memoria: 16564088 KB totali (15,8 GiB), 5198512 KB liberi (5,0 GiB), nessun processo dell'editor trovato. Epic consiglia 32 GB (R0-003): è il limite più stretto.

## Coder esterni
- `python tools/pa_ext.py check`: configurazione `opencode-go` collegata; `deepseek`, `qwen38-flash`, `qwen38-max` tutti `ok`.
- `python tools/pa_ext.py set --show`: predefinito `opencode-go/deepseek`, ripiego `opencode-go/qwen38-max`. Mai `in-house`.
- Fuori dal progetto possono leggere solo `C:/Users/zanto/Epic Games/UE_5.9`: permesso dato da Vasile il 2026-12-29.

## Progetto
- `AuraGame/AuraGame.uproject`: creato da Vasile il 2026-12-29, C++, `EngineAssociation` 5.9. Prima compilazione riuscita con MSVC 14.50.35741 e SDK 10.0.26100.0.
- I 753 file di `AuraGame/Content` erano identici (sha1) a file di `UE_5.9/Templates` (`TP_ThirdPerson`, `TemplateResources`).

## Copia esterna
- `origin` = `https://github.com/zanzella/auraGame.git`, **pubblico** per scelta di Vasile (R8), ramo `master`. Letto il 2026-12-29 (T8): vuoto, nessun invio ancora fatto.
- Invia solo Vasile: `docs/guide/02-copia-su-github.md`. Gli agenti non inviano mai.
- File LFS in tutta la storia: 754, 137 MB in `.git/lfs/objects`. GitHub gratuito: 10 GiB di spazio e 10 GiB di traffico al mese, su tutto l'account (R1.1-006).
- Ogni commit contiene nome ed email di Vasile: l'invio li pubblica.
- `SecurityToken` in `AuraGame/Config/DefaultEngine.ini` è del plugin AndroidFileServer, generato da Unreal, non una chiave di un account. Se un giorno si pubblica per Android, va rigenerato.
- `git lfs push --dry-run` si blocca senza accesso a GitHub: non usarlo dagli agenti. Controllo in sola lettura: `git ls-remote origin`.

## Rileggere i valori
- Unreal: `Engine/Build/Build.version`. Compilatore: versione del file `bin/Hostx64/x64/cl.exe`.
- Disco e memoria (PowerShell): `(Get-PSDrive C).Free`; `Get-CimInstance Win32_OperatingSystem | Select TotalVisibleMemorySize,FreePhysicalMemory`.
