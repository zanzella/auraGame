<!-- Converted from Roadmap_Sviluppo_Unreal_Engine_5.docx; tables are one row per line. -->
ROADMAP DI SVILUPPO
Piano incrementale, milestone e criteri di completamento | Versione 0.1
# Principi di produzione
- Sviluppare un sistema funzionante alla volta, evitando di produrre sette mondi incompleti.
- Ogni milestone deve compilare, avviarsi ed essere testabile prima di iniziare la successiva.
- Usare placeholder temporanei solo quando dichiarati; sostituirli prima del polish.
- Tenere il bilanciamento in dati configurabili, non hardcoded.
- La cooperativa è un requisito architetturale: predisporre replicazione e ownership fin dall'inizio, ma implementare il multiplayer completo dopo la validazione del combattimento single player.
| Fase | Attività | Criterio di completamento |
| 0. Pre-produzione tecnica | Verificare versione UE5, toolchain, progetto, plugin, target PC, repository Git, backup e pipeline asset. | Progetto vuoto compilabile; struttura cartelle; convenzioni; documento architettura approvato. |
| 1. Prototipo movimento e camera | Terza persona, locomotion, camera, lock-on opzionale, input, schivata e sprint. | Movimento stabile, camera leggibile, input rimappabile, nessun bug bloccante. |
| 2. Vertical slice combattimento | Attacchi leggeri/pesanti, combo di 2–3 armi prototipo, Vigore, parry normale/perfetto, stun e finisher. | Un incontro completo contro un nemico base e un miniboss è giocabile e testabile. |
| 3. Attributi e progressione | Vita, Vigore, Mente, Forza, Destrezza, Intelligenza, Spirito; XP, level up, punti attributo, morte e recupero XP. | Salvataggio e caricamento coerenti; curve XP configurabili; test dei cap. |
| 4. Chip principali | Implementare dati e comportamento degli 8 Chip, progressione 1–5, abilità e Ultimate individuali. | Ogni Chip può essere equipaggiato, livellato e testato; cambio ai checkpoint. |
| 5. Fusioni | Implementare 28 coppie, profili bonus/malus, Ultimate uniche e regole di ordine Slot 1/2. | Test automatici di simmetria; abilità normali determinate solo dallo Slot 1; Ultimate fusione corretta. |
| 6. Armi ed equipaggiamento | Moveset, statistiche, armature, anelli, collane, monete, materiali e potenziamenti 1–10. | Almeno una famiglia di armi completa; milestone 5/10 con incremento danno ed estetica. |
| 7. Nemici e boss | AI, archetipi nemici, miniboss, boss a fasi, telegraph, ricompense e intro narrative. | Roster iniziale e boss del primo mondo completi; combattimenti leggibili e bilanciabili. |
| 8. Primo mondo completo | Regno medievale: level design, checkpoint, NPC, narrativa, nemici, boss e transizione. | Vertical slice end-to-end con inizio, progressione, boss e salvataggio. |
| 9. Multiplayer co-op | Sessione 2–4 giocatori, progressione condivisa, scaling XP/monete, drop individuali e condivisi, morte/checkpoint. | Test host/client, drop, boss, morte, disconnessione e anti-duplicazione superati. |
| 10. Produzione dei restanti mondi | Egitto, preistoria, foresta incantata, regno oscuro, città futuristica e dimensione cosmica. | Ogni mondo ha identità, nemici, miniboss, boss, checkpoint e progressione integrati. |
| 11. Campagna e bilanciamento | Ritmo storia, difficoltà progressiva, XP, danni, build, cooperativa, economia e durata. | Campagna principale completa, testata e bilanciata; nessun blocco critico. |
| 12. Polish e release preparation | VFX, audio, animazioni, UI, accessibilità, ottimizzazione, QA, bug fixing e build. | Build PC stabile, prestazioni misurate, salvataggi affidabili e checklist release completata. |
# Priorità del primo prototipo
Il primo obiettivo non è costruire l'intero mondo medievale. È realizzare una piccola arena di prova con un personaggio, due armi con moveset distinti, un nemico normale e un miniboss. In questa arena si validano movimento, combo, stamina, parry, stun, finisher, danni, UI e feedback. Solo quando il combattimento è divertente e stabile si passa alla produzione del primo livello narrativo.
# Rischi principali e mitigazioni
| Rischio | Mitigazione |
| Scope troppo ampio per uno sviluppatore singolo | Vertical slice, riuso di sistemi, produzione per milestone, priorità alla campagna principale. |
| 28 fusioni difficili da bilanciare | Data-driven, profili simmetrici, test automatizzati, numeri iniziali conservativi. |
| Costo contenuti e animazioni | Riutilizzare rig e pipeline, differenziare con moveset/VFX/audio e silhouette, non solo asset unici. |
| Multiplayer complesso | Architettura server-authoritative e test di rete fin dal prototipo; evitare logica critica solo client. |
| Progressione troppo rapida in co-op | Curve XP/monete per party size configurabili e testate su 2, 3 e 4 giocatori. |
| Espansione prematura in contenuti secondari | Rimandare quest opzionali, segreti e attività aggiuntive fino alla campagna principale completa. |
# Definition of Done generale
- La funzionalità è implementata e non è soltanto una schermata o un placeholder.
- La funzionalità è testata in gioco e non solo compilata.
- I casi limite e gli errori sono gestiti.
- I dati sono configurabili dove serve.
- La funzionalità è compatibile con salvataggio e multiplayer se pertinente.
- Sono documentati file, dipendenze, limiti e test eseguiti.
