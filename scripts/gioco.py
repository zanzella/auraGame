#!/usr/bin/env python3
"""Un comando per compilare AuraGame ed eseguire le prove automatiche.

Uso:
    python scripts/gioco.py compila
    python scripts/gioco.py prova [filtro]
    python scripts/gioco.py script <file.py> [argomenti...]
    python scripts/gioco.py verifica
    (aggiungi --tempo-massimo <minuti> per cambiare il limite di 30 minuti)
"""

import json
import math
import re
import shutil
import subprocess
import sys
import time
import winreg
from datetime import datetime
from pathlib import Path

# Posizione del progetto ricavata da questo file.
RADICE = Path(__file__).resolve().parent.parent
UPROJECT = RADICE / "AuraGame" / "AuraGame.uproject"
CARTELLA_GIOCO = RADICE / "AuraGame" / "Saved" / "Gioco"

FILTRO_PREDEFINITO = "Aura"
TEMPO_PREDEFINITO_MINUTI = 30
MANTIENI = 5
VERSIONE_COMPILATORE_ATTESA = "14.50."

ESITO_OK = 0
ESITO_AMBIENTE = 1
ESITO_COMPILAZIONE = 2
ESITO_PROVE = 3
ESITO_NESSUNA_PROVA = 4
ESITO_EDITOR_APERTO = 5
ESITO_TEMPO = 6
ESITO_SCRIPT = 7
ESITO_INTERROTTO = 130

# Nomi dei campi scritti da Unreal in index.json.
CAMPI_RISULTATO = ("succeeded", "succeededWithWarnings", "failed", "notRun", "inProcess")

RE_FILTRO = re.compile(r"^[A-Za-z0-9_.+\- ]+$")
RE_TOOLCHAIN = re.compile(r"Using Visual Studio(?: \d{4})? (\S+) toolchain")
RE_RIGA_ERRORE = re.compile(r"\berror\b\s*(?:C\d|LNK\d|:)|fatal error", re.IGNORECASE)
RE_ERRORE_PYTHON = re.compile(r"LogPython: Error: ?(.*)$")
RE_USCITA_AURA = re.compile(r"LogPython:\s*(AURA: .*)$")


class ErroreUso(Exception):
    """Argomenti della riga di comando sbagliati."""


class ErroreAmbiente(Exception):
    """Manca qualcosa per poter lavorare (Unreal, registro, programmi)."""


class ErroreEditorAperto(Exception):
    """Un editor di Unreal e' aperto su questo progetto."""


class ErroreTempo(Exception):
    """Un passo ha superato il tempo massimo."""


def formatta_durata(secondi):
    minuti, resto = divmod(int(round(secondi)), 60)
    return f"{minuti} min {resto:02d} s"


def stampa_uso():
    print("Uso: python scripts/gioco.py compila | prova [filtro] | script <file.py> [argomenti...] | "
          "verifica [--tempo-massimo <minuti>]")


def leggi_minuti(valore):
    try:
        minuti = float(valore.replace(",", "."))
    except ValueError:
        raise ErroreUso(f"il tempo massimo non e' un numero valido: '{valore}'")
    if not math.isfinite(minuti) or minuti <= 0:
        raise ErroreUso("il tempo massimo deve essere un numero di minuti maggiore di zero")
    return minuti


def analizza_argomenti(argv):
    minuti = float(TEMPO_PREDEFINITO_MINUTI)
    resto = []
    indice = 0
    while indice < len(argv):
        voce = argv[indice]
        if voce == "--tempo-massimo":
            if indice + 1 >= len(argv):
                raise ErroreUso("dopo --tempo-massimo serve il numero di minuti")
            minuti = leggi_minuti(argv[indice + 1])
            indice += 2
            continue
        if voce.startswith("--tempo-massimo="):
            minuti = leggi_minuti(voce.split("=", 1)[1])
            indice += 1
            continue
        resto.append(voce)
        indice += 1

    if not resto:
        raise ErroreUso("manca il comando da eseguire")
    comando = resto[0].lower()
    if comando == "compila":
        if len(resto) != 1:
            raise ErroreUso("il comando 'compila' non vuole altri argomenti")
        return comando, None, minuti
    if comando == "prova":
        if len(resto) > 2:
            raise ErroreUso("il comando 'prova' vuole al massimo un filtro")
        filtro = resto[1] if len(resto) == 2 else FILTRO_PREDEFINITO
        if not filtro or not RE_FILTRO.match(filtro):
            raise ErroreUso("il filtro delle prove puo' contenere solo lettere, numeri, spazi e i caratteri _ . + -")
        return comando, filtro, minuti
    if comando == "script":
        if len(resto) < 2:
            raise ErroreUso("il comando 'script' vuole il percorso di un file .py")
        percorso = Path(resto[1])
        if percorso.suffix.lower() != ".py":
            raise ErroreUso(f"il file dello script deve avere estensione .py: '{resto[1]}'")
        for argomento in resto[2:]:
            if '"' in argomento:
                raise ErroreUso("gli argomenti dello script non possono contenere virgolette doppie")
        if not percorso.is_file():
            raise ErroreUso(f"non trovo il file dello script: {percorso}")
        assoluto = percorso.resolve()
        if " " in str(assoluto):
            raise ErroreUso(
                f"il percorso dello script contiene spazi, che Unreal non gestisce bene: {assoluto}. "
                "Sposta lo script in un percorso senza spazi."
            )
        if '"' in str(assoluto):
            raise ErroreUso(f"il percorso dello script contiene virgolette doppie: {assoluto}")
        return comando, (assoluto, resto[2:]), minuti
    if comando == "verifica":
        if len(resto) != 1:
            raise ErroreUso("il comando 'verifica' non vuole altri argomenti")
        return comando, None, minuti
    raise ErroreUso(f"comando sconosciuto: '{resto[0]}'")


def trova_motore():
    try:
        dati = json.loads(UPROJECT.read_text(encoding="utf-8-sig"))
    except OSError as errore:
        raise ErroreAmbiente(f"non riesco a leggere {UPROJECT}: {errore}") from errore
    except ValueError as errore:
        raise ErroreAmbiente(f"il file {UPROJECT} non e' un JSON valido: {errore}") from errore
    associazione = dati.get("EngineAssociation") if isinstance(dati, dict) else None
    if not isinstance(associazione, str) or not associazione:
        raise ErroreAmbiente(f"nel file {UPROJECT} manca il campo EngineAssociation")
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"SOFTWARE\Epic Games\Unreal Engine\Builds") as chiave:
            valore, _ = winreg.QueryValueEx(chiave, associazione)
    except FileNotFoundError as errore:
        raise ErroreAmbiente(
            f"non trovo la versione di Unreal '{associazione}' nel registro di Windows "
            f"(HKCU\\SOFTWARE\\Epic Games\\Unreal Engine\\Builds). "
            f"Installa Unreal oppure correggi EngineAssociation in {UPROJECT}."
        ) from errore
    except OSError as errore:
        raise ErroreAmbiente(
            f"non riesco a leggere il registro di Windows per la versione di Unreal '{associazione}': {errore}"
        ) from errore
    motore = Path(valore)
    if not motore.is_dir():
        raise ErroreAmbiente(f"la cartella di Unreal indicata nel registro non esiste: {motore}")
    return motore


def controlla_editor_chiuso():
    # 1) PowerShell: un processo UnrealEditor* con il nostro .uproject sulla riga di comando.
    script_ps = (
        "$ErrorActionPreference = 'Stop'; "
        "try { "
        "$trovati = Get-CimInstance Win32_Process | Where-Object { "
        "$_.Name -like 'UnrealEditor*' -and $_.CommandLine -like '*AuraGame.uproject*' }; "
        "if ($trovati) { $trovati | ForEach-Object { Write-Output ('{0} {1}' -f $_.ProcessId, $_.Name) } } "
        "} catch { [Console]::Error.WriteLine($_.Exception.Message); exit 2 }"
    )
    try:
        risultato = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", script_ps],
            capture_output=True, text=True, timeout=120,
        )
    except (OSError, subprocess.TimeoutExpired) as errore:
        raise ErroreAmbiente(f"non riesco a controllare se l'editor di Unreal e' aperto (PowerShell): {errore}") from errore
    if risultato.returncode != 0:
        dettaglio = (risultato.stderr or risultato.stdout).strip()
        raise ErroreAmbiente(
            "il controllo dei processi con PowerShell non e' riuscito"
            + (f": {dettaglio}" if dettaglio else f" (codice {risultato.returncode})")
        )
    trovati = [riga.strip() for riga in risultato.stdout.splitlines() if riga.strip()]
    if trovati:
        print("Un editor di Unreal e' aperto su questo progetto. Chiudilo tu prima di riprovare: "
              "questo script non chiude nessun programma.")
        for riga in trovati:
            print(f"  processo: {riga}")
        raise ErroreEditorAperto

    # 2) tasklist: un qualsiasi processo che ha caricato la DLL del modulo del gioco.
    try:
        risultato = subprocess.run(
            ["tasklist", "/m", "UnrealEditor-AuraGame.dll"],
            capture_output=True, text=True, timeout=120,
        )
    except (OSError, subprocess.TimeoutExpired) as errore:
        raise ErroreAmbiente(f"non riesco a controllare se l'editor di Unreal e' aperto (tasklist): {errore}") from errore
    if risultato.returncode != 0:
        dettaglio = (risultato.stderr or risultato.stdout).strip()
        raise ErroreAmbiente(
            "il controllo dei processi con tasklist non e' riuscito"
            + (f": {dettaglio}" if dettaglio else f" (codice {risultato.returncode})")
        )
    righe = [
        riga.strip() for riga in risultato.stdout.splitlines()
        if "unrealeditor-auragame.dll" in riga.lower()
    ]
    if righe:
        print("Un programma che usa il modulo del gioco (UnrealEditor-AuraGame.dll) e' ancora aperto. "
              "Chiudilo tu prima di riprovare: questo script non chiude nessun programma.")
        for riga in righe:
            print(f"  processo: {riga}")
        raise ErroreEditorAperto


def ferma_processo(processo):
    # Ferma solo l'albero di processi avviato da questo script, tramite il suo PID.
    if processo.poll() is not None:
        return
    try:
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(processo.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=60,
        )
    except (OSError, subprocess.TimeoutExpired):
        pass
    try:
        processo.wait(timeout=30)
    except subprocess.TimeoutExpired:
        pass


def esegui_comando(comando, log_path, tempo_massimo, aggiungi=False):
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "ab" if aggiungi else "wb") as log:
        try:
            processo = subprocess.Popen(
                comando,
                cwd=str(RADICE),
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
            )
        except OSError as errore:
            raise ErroreAmbiente(f"non riesco ad avviare un programma necessario: {errore}") from errore
        try:
            codice = processo.wait(timeout=tempo_massimo)
        except subprocess.TimeoutExpired:
            ferma_processo(processo)
            raise ErroreTempo(
                f"il tempo massimo ({formatta_durata(tempo_massimo)}) e' scaduto. "
                f"Ho fermato solo i processi avviati da questo script (PID {processo.pid})."
            )
        except KeyboardInterrupt:
            ferma_processo(processo)
            raise
    return codice


def leggi_testo(percorso):
    try:
        return percorso.read_bytes().decode("utf-8", errors="replace")
    except OSError as errore:
        raise ErroreAmbiente(f"non riesco a leggere il file {percorso}: {errore}") from errore


def nuovo_nome(radice, prefisso):
    radice.mkdir(parents=True, exist_ok=True)
    base = f"{prefisso}-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    candidato = radice / base
    numero = 2
    while candidato.exists():
        candidato = radice / f"{base}-{numero}"
        numero += 1
    return candidato


def pota_vecchi():
    # Tiene solo i 5 log di compilazione e le 5 cartelle di prova e di script piu' recenti creati da questo script.
    log = sorted(CARTELLA_GIOCO.glob("compila-*.log"), key=lambda p: p.stat().st_mtime, reverse=True)
    for vecchio in log[MANTIENI:]:
        try:
            vecchio.unlink()
        except OSError:
            pass
    for prefisso in ("prova-*", "script-*"):
        cartelle = sorted(
            (p for p in CARTELLA_GIOCO.glob(prefisso) if p.is_dir()),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        for vecchia in cartelle[MANTIENI:]:
            shutil.rmtree(vecchia, ignore_errors=True)


def trova_versione_compilatore(testo):
    trovato = RE_TOOLCHAIN.search(testo)
    return trovato.group(1) if trovato else None


def mostra_errori_compilazione(testo):
    righe = [riga.strip() for riga in testo.splitlines() if RE_RIGA_ERRORE.search(riga)]
    if righe:
        print("Errori riportati da Unreal:")
        for riga in righe[:40]:
            print(f"  {riga}")
        if len(righe) > 40:
            print(f"  ... e altri {len(righe) - 40} errori nel log.")
    else:
        print("Unreal non ha stampato righe di errore riconoscibili. Ultime righe del log:")
        for riga in [r for r in testo.splitlines() if r.strip()][-15:]:
            print(f"  {riga}")


def comando_compilazione(build_bat, extra=""):
    return (
        f'cmd.exe /d /s /c ""{build_bat}" AuraGameEditor Win64 Development '
        f'-Project="{UPROJECT}" -WaitMutex{extra}"'
    )


def chiedi_versione_compilatore(build_bat, log_path, tempo_massimo):
    # Quando non c'e' nulla da ricompilare Unreal non stampa il compilatore che userebbe:
    # glielo chiediamo con un controllo che non compila nulla e scrive solo un file di appoggio.
    file_appoggio = CARTELLA_GIOCO / "azioni-da-compilare.json"
    comando = comando_compilazione(build_bat, f' -WriteOutdatedActions="{file_appoggio}"')
    try:
        codice = esegui_comando(comando, log_path, tempo_massimo, aggiungi=True)
    finally:
        try:
            file_appoggio.unlink()
        except OSError:
            pass
    return codice


def compila(motore, tempo_massimo):
    controlla_editor_chiuso()
    build_bat = motore / "Engine" / "Build" / "BatchFiles" / "Build.bat"
    if not build_bat.is_file():
        raise ErroreAmbiente(f"non trovo Build.bat di Unreal: {build_bat}")
    print("Compilo...", flush=True)
    inizio = time.monotonic()
    log_path = Path(str(nuovo_nome(CARTELLA_GIOCO, "compila")) + ".log")
    with open(log_path, "wb"):
        pass
    pota_vecchi()
    codice = esegui_comando(comando_compilazione(build_bat), log_path, tempo_massimo)
    testo = leggi_testo(log_path)
    if codice != 0:
        print(f"La compilazione non e' riuscita (codice {codice}).")
        mostra_errori_compilazione(testo)
        print(f"Log completo: {log_path}")
        return ESITO_COMPILAZIONE
    versione = trova_versione_compilatore(testo)
    if versione is None:
        rimanente = tempo_massimo - (time.monotonic() - inizio)
        if rimanente <= 0:
            raise ErroreTempo(
                f"il tempo massimo ({formatta_durata(tempo_massimo)}) e' scaduto. "
                "Ho fermato solo i processi avviati da questo script."
            )
        codice = chiedi_versione_compilatore(build_bat, log_path, rimanente)
        testo = leggi_testo(log_path)
        versione = trova_versione_compilatore(testo)
        if codice != 0:
            print(f"Errore: il controllo del compilatore non e' riuscito (codice {codice}).")
            print(f"Log completo: {log_path}")
            return ESITO_COMPILAZIONE
    if versione is None:
        print("Errore: non trovo la riga 'Using Visual Studio <versione> toolchain' "
              "nell'output di questa compilazione.")
        print(f"Log completo: {log_path}")
        return ESITO_COMPILAZIONE
    if not versione.startswith(VERSIONE_COMPILATORE_ATTESA):
        print(f"Errore: Unreal ha usato il compilatore {versione}, "
              f"ma serve la versione {VERSIONE_COMPILATORE_ATTESA}x.")
        print(f"Log completo: {log_path}")
        return ESITO_COMPILAZIONE
    print(f"Compilazione riuscita (Visual Studio {versione} toolchain).")
    return ESITO_OK


def mostra_prove_fallite(dati):
    prove = dati.get("tests")
    if not isinstance(prove, list):
        print("  (il file dei risultati non contiene l'elenco delle prove)")
        return
    for prova in prove:
        if not isinstance(prova, dict):
            continue
        if str(prova.get("state", "")).lower() != "fail":
            continue
        percorso = prova.get("fullTestPath", "(percorso sconosciuto)")
        print(f"  Prova fallita: {percorso}")
        messaggi = []
        voci = prova.get("entries")
        if isinstance(voci, list):
            for voce in voci:
                if not isinstance(voce, dict):
                    continue
                evento = voce.get("event")
                if not isinstance(evento, dict):
                    continue
                if str(evento.get("type", "")).lower() != "error":
                    continue
                messaggio = evento.get("message")
                if isinstance(messaggio, str) and messaggio:
                    messaggi.append(messaggio)
        if not messaggi:
            print("    (nessun messaggio di errore registrato)")
        for messaggio in messaggi:
            print(f"    Errore: {messaggio}")


def prova(motore, filtro, tempo_massimo):
    controlla_editor_chiuso()
    editor = motore / "Engine" / "Binaries" / "Win64" / "UnrealEditor-Cmd.exe"
    if not editor.is_file():
        raise ErroreAmbiente(f"non trovo UnrealEditor-Cmd.exe di Unreal: {editor}")
    print("Eseguo le prove...", flush=True)
    cartella = nuovo_nome(CARTELLA_GIOCO, "prova")
    cartella.mkdir()
    pota_vecchi()
    log_path = cartella / "console.log"
    log_unreal = cartella / "unreal.log"
    comando = (
        f'"{editor}" "{UPROJECT}" '
        f'-ExecCmds="Automation RunTests {filtro};Quit" '
        f'-unattended -nullrhi -nosplash -nopause '
        f'-ReportExportPath="{cartella}" -abslog="{log_unreal}" -log'
    )
    codice = esegui_comando(comando, log_path, tempo_massimo)
    testo = leggi_testo(log_unreal if log_unreal.is_file() else log_path)
    log_da_mostrare = log_unreal if log_unreal.is_file() else log_path
    indice = cartella / "index.json"
    if not indice.is_file():
        if "No automation tests matched" in testo:
            print(f"Nessun test trovato per il filtro '{filtro}'.")
            print(f"Log completo: {log_da_mostrare}")
            return ESITO_NESSUNA_PROVA
        print(f"Errore: Unreal non ha scritto il file dei risultati {indice} "
              f"(codice di uscita {codice}).")
        print(f"Log completo: {log_da_mostrare}")
        return ESITO_PROVE
    try:
        dati = json.loads(indice.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as errore:
        print(f"Errore: non riesco a leggere il file dei risultati {indice}: {errore}")
        return ESITO_PROVE
    if not isinstance(dati, dict):
        print(f"Errore: il file dei risultati {indice} non contiene un oggetto JSON.")
        return ESITO_PROVE
    conteggi = {}
    for campo in CAMPI_RISULTATO:
        if campo not in dati:
            print(f"Errore: nel file dei risultati manca il campo '{campo}': {indice}")
            return ESITO_PROVE
        valore = dati[campo]
        if isinstance(valore, bool) or not isinstance(valore, int):
            print(f"Errore: il campo '{campo}' del file dei risultati non e' un numero intero: {valore!r}")
            return ESITO_PROVE
        conteggi[campo] = valore

    passate = conteggi["succeeded"] + conteggi["succeededWithWarnings"]
    fallite = conteggi["failed"]
    print(f"Prove passate: {passate} (con avvisi: {conteggi['succeededWithWarnings']}), "
          f"prove fallite: {fallite}.")

    totale = passate + fallite + conteggi["notRun"] + conteggi["inProcess"]
    if totale == 0:
        print(f"Nessun test trovato per il filtro '{filtro}'.")
        print(f"Log completo: {log_da_mostrare}")
        return ESITO_NESSUNA_PROVA

    if fallite > 0:
        mostra_prove_fallite(dati)
    if conteggi["notRun"] > 0:
        print(f"Attenzione: {conteggi['notRun']} prove non sono state eseguite.")
    if conteggi["inProcess"] > 0:
        print(f"Attenzione: {conteggi['inProcess']} prove erano ancora in corso.")
    if fallite > 0 or conteggi["notRun"] > 0 or conteggi["inProcess"] > 0:
        print(f"Log completo: {log_da_mostrare}")
        return ESITO_PROVE
    if codice != 0:
        print(f"Errore: Unreal ha terminato con codice di uscita {codice} (atteso 0).")
        print(f"Log completo: {log_da_mostrare}")
        return ESITO_PROVE
    print("Tutte le prove sono passate.")
    return ESITO_OK


def esegui_script(motore, percorso, argomenti, tempo_massimo):
    controlla_editor_chiuso()
    editor = motore / "Engine" / "Binaries" / "Win64" / "UnrealEditor-Cmd.exe"
    if not editor.is_file():
        raise ErroreAmbiente(f"non trovo UnrealEditor-Cmd.exe di Unreal: {editor}")
    print(f"Eseguo lo script {percorso}...", flush=True)
    cartella = nuovo_nome(CARTELLA_GIOCO, "script")
    cartella.mkdir()
    pota_vecchi()
    log_path = cartella / "console.log"
    log_unreal = cartella / "unreal.log"
    da_eseguire = str(percorso)
    if argomenti:
        da_eseguire += " " + " ".join(argomenti)
    comando = (
        f'"{editor}" "{UPROJECT}" '
        f'-run=pythonscript -script="{da_eseguire}" '
        f'-unattended -nullrhi -nosplash -nopause '
        f'-abslog="{log_unreal}" -log'
    )
    codice = esegui_comando(comando, log_path, tempo_massimo)
    log_da_mostrare = log_unreal if log_unreal.is_file() else log_path
    testo = leggi_testo(log_da_mostrare)
    errori = []
    for riga in testo.splitlines():
        trovato = RE_ERRORE_PYTHON.search(riga)
        if trovato:
            errori.append(trovato.group(1))
    riuscito = (
        codice == 0
        and log_unreal.is_file()
        and "Python script executed successfully" in testo
        and not errori
    )
    if not riuscito:
        print(f"Errore: lo script non e' riuscito (codice di uscita {codice}).")
        if errori:
            print("Errori riportati da Python:")
            for messaggio in errori[:30]:
                print(f"  {messaggio}")
            if len(errori) > 30:
                print(f"  ... e altri {len(errori) - 30} errori nel log.")
        else:
            print("Python non ha stampato righe di errore riconoscibili.")
        print(f"Log completo: {log_da_mostrare}")
        return ESITO_SCRIPT
    for riga in testo.splitlines():
        trovato = RE_USCITA_AURA.search(riga)
        if trovato:
            print(trovato.group(1))
    print("Script eseguito con successo.")
    return ESITO_OK


def esegui(argv):
    avvio = time.monotonic()
    try:
        comando, filtro, minuti = analizza_argomenti(argv)
        tempo = minuti * 60.0
        motore = trova_motore()
        if comando == "compila":
            esito = compila(motore, tempo)
        elif comando == "prova":
            esito = prova(motore, filtro or FILTRO_PREDEFINITO, tempo)
        elif comando == "script":
            percorso, argomenti = filtro
            esito = esegui_script(motore, percorso, argomenti, tempo)
        else:
            esito = compila(motore, tempo)
            if esito == ESITO_OK:
                esito = prova(motore, FILTRO_PREDEFINITO, tempo)
    except ErroreUso as errore:
        print(f"Errore: {errore}")
        stampa_uso()
        esito = ESITO_AMBIENTE
    except ErroreAmbiente as errore:
        print(f"Errore: {errore}")
        esito = ESITO_AMBIENTE
    except ErroreEditorAperto:
        esito = ESITO_EDITOR_APERTO
    except ErroreTempo as errore:
        print(f"Errore: {errore}")
        esito = ESITO_TEMPO
    except KeyboardInterrupt:
        print("\nInterrotto con Ctrl+C: ho fermato solo i processi avviati da questo script.")
        esito = ESITO_INTERROTTO
    print(f"Tempo totale: {formatta_durata(time.monotonic() - avvio)}")
    return esito


if __name__ == "__main__":
    sys.exit(esegui(sys.argv[1:]))
