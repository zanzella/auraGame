# Soulslike arena: starting base and free placeholder assets (UE5 C++, late 2026)
task: starting base and free placeholder assets for a small third-person melee (Soulslike) test arena
agent: retriever-web
tags: ue5, soulslike, melee, placeholders, licence, fab, mixamo, gasp
## Answer
- Base: use the Third Person C++ template with Variant "None" as the clean base; treat the Combat variant as a reference to read, not a base to build on (its C++ class names, GAS and replication are NOT confirmed).
- Locomotion: Game Animation Sample Project (GASP) migrated into your project. Build with the newest UE you have installed (GASP has a UE 5.8 release, Aug 2026).
- Melee placeholders: Fab free/cheap packs with Manny/Quinn skeleton + Mixamo for gaps (dodge, block, parry, stun, finisher). No single free Fab pack verified to cover all of them.
- Raw files: commit only to a PRIVATE repo (or .gitignore them); never to a public repo.
## Findings
(a) Combat variant. Confirmed (Epic docs, Variants): Third Person has Combat, Side Scroller, Platformer; Combat = "combat mechanics, enemy targeting, built-in health management". Japanese/Korean pages (secondary): simple unarmed combat, combo attacks, AI opponents, health bar/ammo UI, arena map. Japanese page also lists pistol/rifle/grenade (conflicts with a melee-only read). NOT confirmed: C++ class names, StateTree, GAS, replication. Community tutorial exists for custom character via reparenting.
(b) GASP. Released UE 5.4; updated 5.7 (Fab); 5.8 update announced 12 Aug 2026. Docs (page labelled UE 5.9): install via Fab, then Launcher Vault > Create Project. Migrate Animation Sequences from Content/Characters/UEFN_Mannequin/Animations (Migrate or Export); locomotion and climbing reusable. Size: unofficial forum figure ~5.56 GB, version unknown; Fab listing size NOT confirmed. Beginner complexity: medium (Motion Matching, Choosers, IK Rig, IK Retargeter, Enhanced Input). Licence text on Fab listing NOT fetched.
(c) Melee sources (licence/price on Fab NOT fetched unless stated):
- Sword Animation Pack (Animaster Studio): 36 anims, Epic skeleton, attacks/hit reactions/finishers; no dodge/parry noted.
- Greatsword Animation Pack: 7 anims, Manny; no block/dodge noted.
- Simple Sword and Shield Animation Pack: Manny, basic set plus character BP; price unknown.
- Sword & Shield Combat Animation Pack v1.1 (forum, UE 5.4-5.9): 320 anims, no AI; price/licence unknown.
- Paragon/Infinity Blade characters: Epic free content (docs); no melee anim set confirmed. Do not use "Paragon" in game name (trademark note on a Fab listing).
- Mixamo: free, royalty-free for games per Adobe FAQ (snippet); raw-file rule from a 2022 community post only.
(d) Mixamo. Still listed as free (Adobe FAQ via search snippets; helpx page returned 403 to my fetch, so unverified live). Retarget: IK Retargeter from Mixamo skeleton to Manny/Quinn. Root motion: community plugin "Mixamo Animation Retargeting 2" adds a root bone and needs normal + in-place versions. Forum: Mixamo root sits between legs; leaving root motion off in UE is a common workaround. Use SKM_Manny_Simple as target per a UE 5.4 tutorial. No 2026-dated tutorial found.
(e) Weapons/sounds. CC0: OpenGameArt "20 sword sound effects attacks and clashes"; OpenGameArt "swishes sound pack" (13 files). Mixkit sword SFX: own licence, not CC0. Sonniss GDC bundles: royalty-free, no attribution (2019 page); check current bundle list. Weapon meshes: NOT searched in depth; use Epic Starter Content or primitive shapes as placeholder.
Licence (Fab Standard summary at fab.com/cla): use commercially/privately; share "directly, via a private repository or in the Project" with collaborators; no resale/standalone redistribution. Public repos not addressed. Whether free assets fall under Standard: NOT confirmed. Forum reading: publishing animation source files on GitHub seems prohibited (unofficial).
Hand-download vs agent split (inference):
- Human: Epic account; add GASP and any free Fab packs to library; Mixamo (Adobe account, FBX, in-place versions); download sound packs and check licence text.
- Agent: write C++ combat classes, input, stamina/parry/stun logic, folder layout, .gitignore for raw asset folders, ASSET_MANIFEST.md (pack, licence, URL, date fetched), retarget checklist.
## Dead ends
- Epic 5.6 news page and Mixamo FAQ page returned HTTP 403 to fetch; relied on search snippets.
- No official Epic C++ docs for Combat variant found; class list unknown.
- No official Paragon git/redistribution statement found.
- No file size for Fab GASP listing or melee packs found.
sources:
- https://dev.epicgames.com/documentation/en-us/unreal-engine/third-person-template-in-unreal-engine (fetched 2026-12-29)
- https://dev.epicgames.com/documentation/unreal-engine/variants-in-game-templates (search snippet, fetched 2026-12-29 via search)
- https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine (fetched 2026-12-29)
- https://www.unrealengine.com/en-US/tech-blog/explore-the-updates-to-the-game-animation-sample-project-in-ue-5-7 (search snippet; fetch 403)
- https://www.unrealengine.com/tech-blog/download-the-latest-game-animation-sample-project-now-updated-for-ue-5-8 (search snippet, 2026-12-29)
- https://dev.epicgames.com/documentation/fab/licenses-and-pricing-in-fab (fetched 2026-12-29)
- https://www.fab.com/cla (fetched 2026-12-29, summary only)
- https://dev.epicgames.com/documentation/en-us/unreal-engine/free-epic-games-content-for-unreal-engine (fetched 2026-12-29)
- https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html (fetch 403; search snippet 2026-12-29)
- https://forums.unrealengine.com/t/mixamo-root-motion-retarget-tutorial/1856864 (search snippet)
- https://forums.unrealengine.com/t/community-tutorial-automatic-animation-retargeting-with-optimized-mixamo-characters-in-unreal-engine-5-4/2111974 (search snippet)
- https://opengameart.org/content/20-sword-sound-effects-attacks-and-clashes (search snippet, 2026-12-29)
- https://opengameart.org/content/swishes-sound-pack (search snippet, 2026-12-29)
- https://mixkit.co/free-sound-effects/sword/ (search snippet, 2026-12-29)
- https://fab.com/s/b10a836dd790 and https://www.fab.com/listings/18f7042c-5ca5-4ce4-8927-7b4cd1cedc79?lang=en (search snippet, 2026-12-29)
