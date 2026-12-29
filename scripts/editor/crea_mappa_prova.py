# -*- coding: utf-8 -*-
"""Crea o controlla la mappa di prova /Game/Aura/Maps/Lvl_Prova.

Uso (dentro Unreal, tramite scripts/gioco.py script):
    python scripts/gioco.py script scripts/editor/crea_mappa_prova.py
    python scripts/gioco.py script scripts/editor/crea_mappa_prova.py --controlla

Senza argomenti carica o crea la mappa, sistema gli oggetti attesi e la salva
solo se ha cambiato qualcosa; poi la ricarica da disco e la controlla.
Con --controlla carica la mappa senza modificarla e controlla soltanto.
Ogni controllo fallito solleva un'eccezione.
"""

import sys

import unreal

MAPPA = "/Game/Aura/Maps/Lvl_Prova"
MESH_CUBO = "/Engine/BasicShapes/Cube.Cube"
TOLLERANZA = 0.1
TOLLERANZA_ANGOLI = 0.1

# Unico elenco degli oggetti attesi, usato sia dalla creazione sia dal controllo.
# rotazione = (pitch, yaw, roll) in gradi; posizione e scala in centimetri.
OGGETTI_ATTESI = [
    {
        "etichetta": "Prova_Pavimento",
        "classe": unreal.StaticMeshActor,
        "mesh": MESH_CUBO,
        "posizione": (0.0, 0.0, -50.0),
        "rotazione": (0.0, 0.0, 0.0),
        "scala": (40.0, 40.0, 1.0),
    },
    {
        "etichetta": "Prova_Luce",
        "classe": unreal.DirectionalLight,
        "posizione": (0.0, 0.0, 1000.0),
        "rotazione": (-45.0, 30.0, 0.0),
        "scala": (1.0, 1.0, 1.0),
        "mobilita": unreal.ComponentMobility.MOVABLE,
    },
    {
        "etichetta": "Prova_Partenza",
        "classe": unreal.PlayerStart,
        "posizione": (0.0, 0.0, 100.0),
        "rotazione": (0.0, 0.0, 0.0),
        "scala": (1.0, 1.0, 1.0),
    },
]


def _nome_classe(classe):
    return getattr(classe, "__name__", str(classe))


def _nome_oggetto(attore):
    return _nome_classe(attore.get_class())


def _coordinate_vicine(a, b):
    return abs(a - b) <= TOLLERANZA


def _angoli_vicini(a, b):
    differenza = abs(a - b) % 360.0
    return min(differenza, 360.0 - differenza) <= TOLLERANZA_ANGOLI


def _componente_statico(attore):
    componente = attore.get_component_by_class(unreal.StaticMeshComponent)
    if componente is None:
        raise RuntimeError(f"L'oggetto '{attore.get_actor_label()}' non ha un componente StaticMeshComponent.")
    return componente


def _componente_luce(attore):
    componente = attore.get_component_by_class(unreal.DirectionalLightComponent)
    if componente is None:
        raise RuntimeError(f"L'oggetto '{attore.get_actor_label()}' non ha un componente DirectionalLightComponent.")
    return componente


def _carica_mesh(percorso):
    mesh = unreal.EditorAssetLibrary.load_asset(percorso)
    if mesh is None:
        raise RuntimeError(f"Non trovo la mesh {percorso}.")
    return mesh


def _percorso_mesh(attore):
    node = _componente_statico(attore).get_editor_property("static_mesh")
    if node is None:
        return None
    return node.get_path_name().lower()


def _mesh_corretta(attore, percorso_atteso):
    return _percorso_mesh(attore) == percorso_atteso.lower()


def _mobilita_corrente(attore):
    return _componente_luce(attore).get_editor_property("mobility")


def _posizione_corretta(attore, atteso):
    posizione = attore.get_actor_location()
    x, y, z = atteso["posizione"]
    return (
        _coordinate_vicine(posizione.x, x)
        and _coordinate_vicine(posizione.y, y)
        and _coordinate_vicine(posizione.z, z)
    )


def _rotazione_corretta(attore, atteso):
    rotazione = attore.get_actor_rotation()
    pitch, yaw, roll = atteso["rotazione"]
    return (
        _angoli_vicini(rotazione.pitch, pitch)
        and _angoli_vicini(rotazione.yaw, yaw)
        and _angoli_vicini(rotazione.roll, roll)
    )


def _scala_corretta(attore, atteso):
    scala = attore.get_actor_scale3d()
    x, y, z = atteso["scala"]
    return (
        _coordinate_vicine(scala.x, x)
        and _coordinate_vicine(scala.y, y)
        and _coordinate_vicine(scala.z, z)
    )


def _verifica_attore(attore, atteso):
    etichetta = atteso["etichetta"]
    if not isinstance(attore, atteso["classe"]):
        raise RuntimeError(
            f"L'oggetto '{etichetta}' ha classe {_nome_oggetto(attore)}, "
            f"ma doveva essere {_nome_classe(atteso['classe'])}."
        )
    if "mesh" in atteso and not _mesh_corretta(attore, atteso["mesh"]):
        raise RuntimeError(
            f"L'oggetto '{etichetta}' usa la mesh {_percorso_mesh(attore) or '(nessuna)'}, "
            f"ma doveva usare {atteso['mesh']}."
        )
    if not _posizione_corretta(attore, atteso):
        posizione = attore.get_actor_location()
        raise RuntimeError(
            f"L'oggetto '{etichetta}' si trova in ({posizione.x}, {posizione.y}, {posizione.z}), "
            f"ma doveva stare in {atteso['posizione']}."
        )
    if not _rotazione_corretta(attore, atteso):
        rotazione = attore.get_actor_rotation()
        raise RuntimeError(
            f"L'oggetto '{etichetta}' ha rotazione (pitch {rotazione.pitch}, yaw {rotazione.yaw}, "
            f"roll {rotazione.roll}), ma doveva avere (pitch, yaw, roll) {atteso['rotazione']}."
        )
    if not _scala_corretta(attore, atteso):
        scala = attore.get_actor_scale3d()
        raise RuntimeError(
            f"L'oggetto '{etichetta}' ha scala ({scala.x}, {scala.y}, {scala.z}), "
            f"ma doveva avere {atteso['scala']}."
        )
    if "mobilita" in atteso and _mobilita_corrente(attore) != atteso["mobilita"]:
        raise RuntimeError(
            f"L'oggetto '{etichetta}' ha mobilita' {_mobilita_corrente(attore)}, "
            f"ma doveva essere {atteso['mobilita']}."
        )


def _controlla_mappa(sottosistema_attori):
    # Controllo in sola lettura: esattamente un attore per ogni etichetta attesa, con le proprieta' giuste.
    for atteso in OGGETTI_ATTESI:
        etichetta = atteso["etichetta"]
        trovati = [
            attore for attore in sottosistema_attori.get_all_level_actors()
            if attore.get_actor_label() == etichetta
        ]
        if len(trovati) != 1:
            raise RuntimeError(
                f"Per l'oggetto '{etichetta}' dovevo trovare un solo attore, invece ne ho trovati {len(trovati)}."
            )
        _verifica_attore(trovati[0], atteso)


def _correggi_attore(attore, atteso):
    # Porta l'attore alle proprieta' attese; restituisce i nomi di cio' che ha cambiato.
    etichetta = atteso["etichetta"]
    if not isinstance(attore, atteso["classe"]):
        raise RuntimeError(
            f"L'oggetto '{etichetta}' ha classe {_nome_oggetto(attore)}, "
            f"ma doveva essere {_nome_classe(atteso['classe'])}: non posso correggerlo."
        )
    correzioni = []
    if "mobilita" in atteso and _mobilita_corrente(attore) != atteso["mobilita"]:
        _componente_luce(attore).set_mobility(atteso["mobilita"])
        correzioni.append("mobilita'")
    if "mesh" in atteso and not _mesh_corretta(attore, atteso["mesh"]):
        mesh = _carica_mesh(atteso["mesh"])
        if not _componente_statico(attore).set_static_mesh(mesh):
            raise RuntimeError(f"Non sono riuscito a impostare la mesh di '{etichetta}'.")
        correzioni.append("mesh")
    if not _posizione_corretta(attore, atteso):
        x, y, z = atteso["posizione"]
        if not attore.set_actor_location(unreal.Vector(x, y, z), False, False):
            raise RuntimeError(f"Non sono riuscito a spostare '{etichetta}'.")
        correzioni.append("posizione")
    if not _rotazione_corretta(attore, atteso):
        pitch, yaw, roll = atteso["rotazione"]
        if not attore.set_actor_rotation(unreal.Rotator(pitch=pitch, yaw=yaw, roll=roll), False):
            raise RuntimeError(f"Non sono riuscito a ruotare '{etichetta}'.")
        correzioni.append("rotazione")
    if not _scala_corretta(attore, atteso):
        x, y, z = atteso["scala"]
        attore.set_actor_scale3d(unreal.Vector(x, y, z))
        correzioni.append("scala")
    return correzioni


def _crea_attore(sottosistema_attori, atteso):
    x, y, z = atteso["posizione"]
    pitch, yaw, roll = atteso["rotazione"]
    attore = sottosistema_attori.spawn_actor_from_class(
        atteso["classe"],
        unreal.Vector(x, y, z),
        unreal.Rotator(pitch=pitch, yaw=yaw, roll=roll),
    )
    if attore is None:
        raise RuntimeError(f"Non sono riuscito a creare l'oggetto '{atteso['etichetta']}'.")
    attore.set_actor_label(atteso["etichetta"])
    _correggi_attore(attore, atteso)
    return attore


def _crea_o_aggiorna(sottosistema_attori, livello):
    esisteva = unreal.EditorAssetLibrary.does_asset_exist(MAPPA)
    if esisteva:
        if not livello.load_level(MAPPA):
            raise RuntimeError(f"Non sono riuscito a caricare la mappa {MAPPA}.")
        print(f"AURA: Caricata la mappa esistente {MAPPA}.", flush=True)
    else:
        if not livello.new_level(MAPPA, False):
            raise RuntimeError(f"Non sono riuscito a creare la mappa {MAPPA}.")
        print(f"AURA: Creata la nuova mappa {MAPPA}.", flush=True)

    modifiche = 0
    for atteso in OGGETTI_ATTESI:
        etichetta = atteso["etichetta"]
        trovati = [
            attore for attore in sottosistema_attori.get_all_level_actors()
            if attore.get_actor_label() == etichetta
        ]
        if not trovati:
            _crea_attore(sottosistema_attori, atteso)
            modifiche += 1
            print(f"AURA: Creato l'oggetto {etichetta} ({_nome_classe(atteso['classe'])}).", flush=True)
            continue
        attore = trovati[0]
        if len(trovati) > 1:
            for extra in trovati[1:]:
                if not sottosistema_attori.destroy_actor(extra):
                    raise RuntimeError(f"Non sono riuscito a eliminare un oggetto '{etichetta}' in piu'.")
                modifiche += 1
            print(f"AURA: Eliminati {len(trovati) - 1} oggetti '{etichetta}' in piu'.", flush=True)
        for correzione in _correggi_attore(attore, atteso):
            modifiche += 1
            print(f"AURA: Corretto {etichetta}: {correzione}.", flush=True)

    if modifiche > 0:
        if not livello.save_current_level():
            raise RuntimeError(f"Non sono riuscito a salvare la mappa {MAPPA}.")
        print(f"AURA: Salvata la mappa {MAPPA} ({modifiche} modifiche).", flush=True)
    else:
        print(f"AURA: Nessuna modifica necessaria alla mappa {MAPPA}.", flush=True)

    if not livello.load_level(MAPPA):
        raise RuntimeError(f"Non sono riuscito a ricaricare la mappa {MAPPA} da disco.")
    print(f"AURA: Mappa ricaricata da disco, controllo finale...", flush=True)
    _controlla_mappa(sottosistema_attori)
    print(f"AURA: Controllo finale superato: {len(OGGETTI_ATTESI)} oggetti a posto.", flush=True)


def _solo_controllo(sottosistema_attori, livello):
    if not unreal.EditorAssetLibrary.does_asset_exist(MAPPA):
        raise RuntimeError(f"La mappa {MAPPA} non esiste.")
    if not livello.load_level(MAPPA):
        raise RuntimeError(f"Non sono riuscito a caricare la mappa {MAPPA}.")
    print(f"AURA: Caricata la mappa {MAPPA} per il controllo.", flush=True)
    _controlla_mappa(sottosistema_attori)
    print(f"AURA: Controllo superato: {len(OGGETTI_ATTESI)} oggetti a posto.", flush=True)


def main():
    argomenti = sys.argv[1:]
    if argomenti not in ([], ["--controlla"]):
        raise RuntimeError(f"Argomenti non validi: {' '.join(argomenti)}. Usa solo --controlla, oppure nessun argomento.")
    livello = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if livello is None:
        raise RuntimeError("Non trovo il LevelEditorSubsystem di Unreal.")
    sottosistema_attori = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    if sottosistema_attori is None:
        raise RuntimeError("Non trovo l'EditorActorSubsystem di Unreal.")
    if argomenti == ["--controlla"]:
        _solo_controllo(sottosistema_attori, livello)
    else:
        _crea_o_aggiorna(sottosistema_attori, livello)


main()
