# How we work — aura

<!-- The card: standing facts for every agent. Never appended to; the cap is
     card.max_chars in .claude/pa.json (default 10000) on the project's own lines (PA3's lines don't count).
     Each role prints its slice with `tools/card.py slice <role>`.
     Written at install (interview) and edited in the same task as whatever changed it (H7). -->

## Project <!-- roles: claude expert coder planner review auditor curator -->
aura — Action RPG Soulslike in terza persona, Unreal Engine 5, PC, solo o co-op 2–4; pre-produzione; progetto in `AuraGame/`.
Design (in Italian; the GDD is the source of truth for the game): `docs/design/GDD_Action_RPG_Soulslike.md`,
`docs/design/Roadmap_Sviluppo_Unreal_Engine_5.md`, `docs/design/Prompt_Tecnico_Unreal_Engine_5.md`.
The developer writes Italian: answer and present plans in Italian.
Constitution `PROJECT_CONTEXT.md`; roadmap `GENERATION_PLAN.md`;
rules `rules/INDEX.md`; techniques `cookbook/INDEX.md`; ops detail `docs/ops/INDEX.md`.

## Developer <!-- roles: claude planner review auditor curator -->
Code is written ONLY by external coders (OpenCode Go), NEVER by a Claude agent (no in-house `pa-coder`, no
in-house escalation, no small code edits by Claude). If both external models fail, the task is `blocked`.
## External coders <!-- roles: claude expert planner -->
All code: `opencode-go/deepseek`; if it fails, `opencode-go/qwen38-max`; never in-house. This replaces
`qwen38-flash` wherever the phase 1.1 plan names it. `tools/pa_ext.py` carries a local patch for OpenCode headers.
Who: Vasile Barbu. Experience: beginner. Domain: aura.
Preferences: recommendations, not questions. Plain-English recaps at phase end. A notification
whenever anything waits on them. Autonomy: full inside an approved plan; stop only at the two gates. Notification channel: toast.
The developer pushes; agents never do. They ratify rules at the next plan approval.

## Tools <!-- roles: expert coder planner review auditor curator -->
PY = C:/Users/zanto/AppData/Local/Programs/Python/Python312/python.exe

| Name | Command | Purpose |
|---|---|---|
| launch | `PY tools/launch.py --state-json` | the state detector: the mod's read-only report; never typed by the developer |
| plan_edit | `PY tools/plan_edit.py` | the only writer of `PHASE_PLAN.md` (status, Changes, add/reopen) |
| status | `PY tools/status.py` | `.run/status.json` for the statusline; INBOX consume; waiting flags |
| task_log | `PY tools/task_log.py` | lint and finish a task summary |
| research_add | `PY tools/research_add.py` | allocate a report id, write the index line |
| rules_add | `PY tools/rules_add.py` | add, supersede, promote, retire a rule |
| skill_add | `PY tools/skill_add.py` | turn a `workflow:` gotcha into `.claude/skills/<name>/SKILL.md` |
| cookbook_add | `bash tools/cookbook_add.sh` | add a cookbook entry and its index line |
| phaseend_index | `PY tools/phaseend_index.py` | assemble and archive a PhaseEnd; `history` rebuilds `docs/PHASE_HISTORY.md` |
| genend_index | `PY tools/genend_index.py` | assemble a GenerationEnd |
| commit_task | `bash tools/commit_task.sh` | the only commit path; explicit paths, no trailers, never pushes |
| run | `bash tools/run.sh` | any command that may print >40 lines |
| curate | `PY tools/curate.py` | `memory --route\|--reindex`, `rules --reseed\|--demote`, `cookbook --demote`, `claude-md\|card --refresh`, `living-docs --entry`, `how-we-work --retire`; `--dry-run` first |
| gioco | `PY scripts/gioco.py compila\|prova [filtro]\|verifica\|script <file.py> [args]` | build the Unreal project, run its automation tests, run a Python script in the editor (`docs/ops/editor-da-script.md`); `Verifica.bat` is the double-click form for the developer |

## Skills <!-- roles: expert planner -->
<!-- one line per captured workflow; the SKILL.md is the canonical text -->
- <!-- TODO SKILL_NAME: no source found --> — <what it automates, when to invoke it>

## Paths <!-- roles: claude expert coder planner review auditor curator -->
- Oracles (the ground truth X3 names): <!-- TODO ORACLES: no source found -->
- Data: <!-- TODO DATA_PATHS: no source found -->
- Generated (never hand-edited, H1): <!-- TODO GENERATED_PATHS: no source found -->
- Hand-edited: <!-- TODO HAND_EDITED_PATHS: no source found -->
- Scratch: all of a phase's work in `.run/` goes under `.run/<phase>/` (gitignored; never the system temp), nowhere
  else in `.run/`. It is a temp folder only, never a home for long-term content: what the project needs lives in its
  proper place in the repo, and nothing tracked points into `.run/`. A tool or coder deletes the copies it made
  (tree copies, build output) when done with them; an expert, at its task's end, moves what later tasks, docs or
  tools need to its proper place and deletes leftover copies; the phase's cleanup task checks the rest and the
  close deletes it.
- Tool data: no tool reads a phase's scratch by a fixed path. A tool whose data is missing rebuilds it or stops with
  a message naming the command that rebuilds it; it never skips a check quietly.

## Build / run / test <!-- roles: claude expert coder planner review auditor curator -->
- Build: `PY scripts/gioco.py compila` (editor closed on this project; the script stops if it is open, never closes it)
- Run: `<!-- TODO RUN_COMMAND: no source found -->`
- Test / the gate: `PY scripts/gioco.py verifica` (build + tests `Aura`) — green means exit 0: MSVC 14.50, at least one test passed, none failed or left unrun
- Modes: `prova [filtro]` runs only the tests, on the last build (default filter `Aura`); `--tempo-massimo <min>` per step, default 30
- Exit codes: 1 environment/usage · 2 build · 3 test failed · 4 no test found · 5 editor open · 6 timeout · 7 editor script failed. Logs: `AuraGame/Saved/Gioco/` (5 newest kept)
- Tests live in `AuraGame/Source/AuraGame/Tests/`, names `Aura.<Area>.<Name>`
Long gates go through `tools/run.sh` with a raised timeout, never a poll loop.

## Conventions & house style <!-- roles: claude expert coder planner review auditor curator -->
- Game folders, names, and where numbers live: `docs/architettura/ARCHITETTURA.md` §2 and §8 (binding once its `Stato:` line says approved)
<!-- project-specific only; the general house style is in the project-architect skill -->

## Environment <!-- roles: claude expert coder planner review auditor curator -->
- OS / shells: Windows / powershell
- Python: C:/Users/zanto/AppData/Local/Programs/Python/Python312/python.exe (3.12.10)
- Pins: Unreal 5.9.0 (`C:/Users/zanto/Epic Games/UE_5.9`), MSVC 14.50.35741, Windows SDK 10.0.26100.0 — detail in `docs/ops/ambiente.md`
- Harness gotchas that bite here: <!-- TODO HARNESS_GOTCHAS: no source found -->

## Docs map <!-- roles: expert coder planner review auditor curator -->
- `docs/ops/INDEX.md` — setup, env, pins, per-topic ops notes
- `docs/architettura/ARCHITETTURA.md` — game architecture: folders, names, classes, abilities, network, data, enemies (proposal until its `Stato:` line says approved)
- `cookbook/INDEX.md` — techniques, grep by tag
- `rules/INDEX.md` — full rule texts
- `phase-ends/TASK_INDEX.md`, `phase-ends/RESEARCH_INDEX.md` — what was done and what was learned
- `docs/research-archive/` — migrated legacy reports
- `docs/retired/` — everything moved out of the load order

## Living docs <!-- roles: claude expert planner curator -->
- `docs/architettura/ARCHITETTURA.md` — updated in the same task that changes the architecture
