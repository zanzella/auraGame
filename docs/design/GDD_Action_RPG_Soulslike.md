<!-- Converted from GDD_Action_RPG_Soulslike.docx; tables are one row per line. -->
GAME DESIGN DOCUMENT
Progetto originale action RPG / Soulslike – Unreal Engine 5 | Versione di progettazione 0.1
# 1. Visione del progetto
Gioco d'azione in terza persona che combina profondità e tensione da Soulslike con un combattimento più dinamico, combo, magie, abilità speciali, schivate, parry e finisher contestuali. Il progetto è pensato per PC, con campagna giocabile in single player oppure in cooperativa fino a quattro giocatori.
- Obiettivo narrativo: campagna principale indicativamente di 20–25 ore, con contenuti opzionali futuri.
- Direzione artistica: fantasy epico, fantascienza e surrealismo, con mondi distinti collegati dalla logica del sogno.
- Principio di produzione: prima realizzare un vertical slice completo e funzionante, poi ampliare i mondi.
# 2. Premessa narrativa
Il protagonista è un ragazzo di 15 anni, appassionato di videogiochi, libri e cinema di fantascienza. Mentre torna a casa da scuola viene investito da un veicolo e cade in coma. L'avventura si svolge nel sogno che attraversa durante il coma. Il protagonista non sa inizialmente di essere in coma: frammenti di voci, suoni e conversazioni provenienti dal mondo reale penetrano nel sogno e vengono trasformati in personaggi, luoghi, dialoghi, mostri e ricordi.
- La rivelazione deve essere graduale, attraverso indizi ambientali, voci, frasi ricorrenti, oggetti e riconoscimenti.
- Molti boss sono trasformazioni fantastiche di persone conosciute dal protagonista; altri derivano dalle sue passioni e immaginazione.
- La storia deve funzionare integralmente in single player: gli amici in cooperativa non devono essere necessari per spiegare eventi o ricordi.
- I boss devono avere identità, motivazioni e una breve introduzione narrativa, non essere incontri casuali.
# 3. Struttura dei mondi
| Mondo | Direzione visiva e contenuti |
| Regno medievale | Castelli, villaggi decadenti, cavalieri, rovine e creature fantasy. Primo mondo e tutorial narrativo. |
| Dimensione egizia | Deserto, piramidi, templi, tombe, statue colossali e creature mitologiche. |
| Mondo preistorico | Giungla, vulcani, fauna preistorica e dinosauri; possibile boss T-Rex legato alla passione del protagonista. |
| Foresta incantata | Alberi giganteschi, magia, rovine, creature e percorsi misteriosi. |
| Regno oscuro | Ambiente corrotto, morte, ombre, necromanzia e creature inquietanti. |
| Città futuristica | Megastrutture, neon, robot, tecnologia avanzata e armi fantascientifiche. |
| Dimensione cosmica | Pianeti sospesi, nebulose, architetture impossibili e paesaggi surreali. |
La progressione della campagna è principalmente lineare, con percorsi secondari ed esplorazione locale. I mondi possono essere giustapposti in modo impossibile perché sono costruiti dalla logica del sogno. Missioni secondarie, boss opzionali e aree segrete sono contenuti di espansione successivi, non prerequisiti del primo prototipo.
# 4. Attributi e progressione del personaggio
| Attributo | Funzione |
| Vita | Determina i punti vita massimi. |
| Vigore | Determina la risorsa per schivate, corsa, attacchi, parate e altre azioni fisiche. |
| Mente | Determina principalmente la quantità massima di Mana. |
| Forza | Scala l'efficacia delle armi basate sulla forza. |
| Destrezza | Scala l'efficacia delle armi rapide e tecniche. |
| Intelligenza | Potenzia magie arcane, elementali e conoscitive. |
| Spirito | Potenzia poteri sacri, oscuri, spirituali e necromantici. |
- Ogni livello del personaggio concede un punto attributo.
- Ogni attributo può arrivare a 99. Il costo in XP cresce progressivamente.
- Il livello complessivo deriva dalla progressione degli attributi/punti investiti; la formula esatta va implementata e documentata in modo coerente.
- Il completamento della campagna non deve consentire normalmente di portare tutti gli attributi a 99.
- XP non spesi vengono persi alla morte e possono essere recuperati tornando al punto della morte.
# 5. Combattimento
## 5.1 Attacchi, combo e abilità
- Attacchi leggeri e pesanti, schivate, parata normale, parry perfetto, abilità del Chip attivo e Ultimate.
- Il giocatore dispone indicativamente di una o due abilità attive, da definire con test di bilanciamento. Non devono essere spammabili: usare cooldown e costi di risorsa quando appropriato.
- Le combo sono specifiche per arma: circa 3 colpi per armi molto pesanti, 4–5 per armi medie, 5–6 per pugnali e armi molto rapide.
- Il danno complessivo delle combo deve essere bilanciato: il numero maggiore di colpi non deve rendere automaticamente superiore un'arma veloce.
- Armi pesanti: animazioni più lente, maggiore impatto e potenziale di interruzione. Armi rapide: più colpi, maggiore mobilità e finestre di attacco più brevi.
## 5.2 Parry
- Il parry perfetto richiede tempismo preciso e una finestra di attivazione stretta.
- Riduce moltissimo il danno ricevuto, ma non lo azzera.
- Consuma Vigore, ma meno della parata normale.
- Se intercetta un attacco leggero, respinge il nemico e crea una finestra di contrattacco.
## 5.3 Mana e finisher
- Il Mana si rigenera automaticamente anche durante il combattimento; velocità di rigenerazione e costi sono parametri da bilanciare.
- Le finisher possono attivarsi su nemici stunnati oppure con pochissima vita.
- Le finisher devono essere contestuali e variate, non disponibili in ogni occasione e non ripetitive.
# 6. Sistema dei Chip
I Chip definiscono l'identità di combattimento. Il giocatore equipaggia due Chip in due slot. Lo Slot 1 determina il set di abilità normali utilizzabili. Lo Slot 2 contribuisce alla combinazione, ma non aggiunge il proprio set di abilità normali. La coppia determina un profilo di fusione e una Ultimate esclusiva.
- Invertire i Chip non cambia bonus, malus o Ultimate della fusione: cambia soltanto il set di abilità normali, perché cambia il Chip nello Slot 1.
- La Ultimate della fusione sostituisce la Ultimate individuale del Chip nello Slot 1 finché la fusione è attiva.
- Ogni Chip e ogni fusione ha un kit predefinito; non si possono spostare liberamente abilità tra configurazioni.
- Una fusione richiede due Chip differenti entrambi al livello 5. Non consuma i Chip e non ha livelli di maestria aggiuntivi.
- Le fusioni hanno un profilo statistico proprio: bonus e malus non sono la somma aritmetica dei due Chip.
## 6.1 Otto Chip principali
| Chip | Identità e affinità | Abilità / Ultimate individuale |
| Guerriero | Combattimento fisico versatile; Forza e Vigore. | Fendente devastante; Ultimate individuale: Assalto del Campione. |
| Mago | Magia arcana ed elementale; Intelligenza e Mente. | Esplosione Arcana; Ultimate individuale: Cataclisma. |
| Cybernetic | Tecnologia e combattimento ibrido; Destrezza e Intelligenza. | Sovraccarico; Ultimate individuale: Protocollo di Distruzione. |
| Cacciatore | Attacchi a distanza e precisione; Destrezza e Vigore. | Colpo Predatore; Ultimate individuale: Pioggia della Caccia. |
| Assassino | Eliminazione rapida, mobilità e attacchi alle spalle; Destrezza. | Passo d'Ombra; Ultimate individuale: Esecuzione Fantasma. |
| Paladino | Difesa e poteri sacri; Spirito e Vita. | Giudizio Sacro; Ultimate individuale: Sentenza Divina. |
| Evocatore | Evocazioni e controllo delle entità; Spirito e Mente. | Evocazione Minore; Ultimate individuale: Armata degli Spiriti. |
| Titano | Potenza fisica e resistenza; Forza e Vita. | Impatto Colossale; Ultimate individuale: Ira del Titano. |
## 6.2 Progressione Chip
| Livello | Effetto |
| 1 – Attivazione | Sblocco del Chip e bonus passivo iniziale. |
| 2 – Specializzazione | Miglioramento del bonus passivo. |
| 3 – Evoluzione | Sblocco di una nuova abilità del Chip. |
| 4 – Affinità | Potenziamento dell'efficacia del Chip/abilità. |
| 5 – Maestria | Bonus avanzato, Ultimate individuale e possibilità di fusione. |
I due Chip equipaggiati guadagnano esperienza secondo le regole da bilanciare; la XP Chip è separata dalla XP del personaggio.
## 6.3 Le 28 fusioni
| Coppia | Nome | Bonus proposti | Malus proposti | Ultimate di fusione |
| Guerriero + Mago | Spellblade | Forza, Intelligenza | Vigore, Spirito | Tempesta Runica: combo di fendenti magici ad area. |
| Guerriero + Cybernetic | Cavaliere Tecnologico | Forza, Destrezza | Spirito, Mente | Arsenal da Battaglia: sequenza di attacchi tecnologici. |
| Guerriero + Cacciatore | Esploratore da Guerra | Forza, Destrezza | Intelligenza, Spirito | Dominio del Campo: attacchi ravvicinati e a distanza. |
| Guerriero + Assassino | Duellante | Forza, Destrezza | Mente, Spirito | Danza delle Lame: combo rapida di fendenti. |
| Guerriero + Paladino | Templare | Forza, Spirito, Vita | Destrezza, Mente | Crociata Divina: sequenza di attacchi sacri. |
| Guerriero + Evocatore | Cavaliere Spettrale | Forza, Spirito | Destrezza, Intelligenza | Legione dei Caduti: guerrieri spettrali attaccano insieme. |
| Guerriero + Titano | Berserker | Forza, Vita | Intelligenza, Destrezza | Devastazione: sequenza di colpi colossali. |
| Mago + Cybernetic | Tecnomante | Intelligenza, Mente | Forza, Vita | Reazione Dimensionale: scarica energetica ad area. |
| Mago + Cacciatore | Arciere Arcano | Destrezza, Intelligenza | Forza, Vita | Costellazione di Frecce: pioggia di proiettili magici. |
| Mago + Assassino | Incantatore d'Ombra | Intelligenza, Destrezza | Vigore, Forza | Eclissi Oscura: oscurità e lame d'energia. |
| Mago + Paladino | Custode Arcano | Intelligenza, Spirito | Forza, Destrezza | Rivelazione Divina: esplosione arcana e sacra. |
| Mago + Evocatore | Arcanista | Intelligenza, Mente, Spirito | Forza, Vigore | Convergenza Arcana: fusione di energie magiche. |
| Mago + Titano | Colosso Arcano | Forza, Intelligenza | Destrezza, Mente | Frattura Arcana: esplosione magica dal terreno. |
| Cybernetic + Cacciatore | Sentinella | Destrezza, Intelligenza | Forza, Spirito | Raffica Orbitale: sistema automatizzato d'attacco. |
| Cybernetic + Assassino | Phantom | Destrezza, Intelligenza | Vigore, Spirito | Protocollo Fantasma: sequenza di eliminazioni rapide. |
| Cybernetic + Paladino | Custode Meccanico | Vita, Intelligenza | Destrezza, Spirito | Fortezza Mobile: protezione energetica e attacchi potenziati. |
| Cybernetic + Evocatore | Sciamante | Intelligenza, Mente | Forza, Destrezza | Sciame Sintetico: unità automatizzate attaccano i nemici. |
| Cybernetic + Titano | Colossus | Forza, Vita, Intelligenza | Destrezza, Spirito | Cannone Colossale: grande scarica energetica. |
| Cacciatore + Assassino | Predator | Destrezza, Vigore | Forza, Spirito | Caccia Mortale: attacchi ravvicinati e a distanza. |
| Cacciatore + Paladino | Arciere Celeste | Destrezza, Spirito | Forza, Mente | Giudizio Celeste: pioggia di frecce luminose. |
| Cacciatore + Evocatore | Domatore Spettrale | Destrezza, Spirito | Forza, Intelligenza | Branco Ancestrale: creature spirituali assistono il giocatore. |
| Cacciatore + Titano | Ammazzagiganti | Forza, Destrezza | Intelligenza, Mente | Abbattimento Colossale: attacco devastante sul bersaglio. |
| Assassino + Paladino | Giustiziere | Destrezza, Spirito | Vita, Mente | Esecuzione Divina: sequenza di fendenti energetici. |
| Assassino + Evocatore | Reaper | Destrezza, Spirito | Forza, Vita | Raccolta delle Anime: attacchi spettrali concatenati. |
| Assassino + Titano | Macellaio | Forza, Destrezza | Intelligenza, Mente | Carneficina: serie di colpi devastanti. |
| Paladino + Evocatore | Araldo Celeste | Spirito, Vita, Mente | Forza, Destrezza | Schiere Celesti: entità sacre attaccano e proteggono. |
| Paladino + Titano | Colosso Divino | Vita, Forza, Spirito | Destrezza, Intelligenza | Ira Divina: manifestazione sacra colossale. |
| Evocatore + Titano | Titano Necrotico | Forza, Spirito, Vita | Destrezza, Intelligenza | Colosso dei Dannati: evoca una creatura gigantesca. |
Nota: nomi, bonus/malus qualitativi e concept delle Ultimate sono proposte di design da validare con prototipi. Le descrizioni non sono ancora specifiche tecniche complete di hitbox, danni, durata, cooldown, costo Mana o animazioni.
# 7. Armi ed equipaggiamento
- Nessuna rarità: un'arma non è migliore solo perché appartiene a una fascia di rarità.
- Ogni arma ha statistiche, animazioni, moveset, combo, velocità, portata e stile propri.
- Tipologie previste: spade, spadoni, katane, lance, alabarde, asce, pugnali, doppie lame, archi, balestre, armi a distanza, bastoni, catalizzatori e armi tecnologiche.
- Equipaggiamento: quattro parti d'armatura, armi, anelli e collane.
- Le armi possono essere utilizzate da qualunque Chip; affinità e attributi influenzano l'efficacia senza bloccare rigidamente l'uso.
- Potenziamento arma da livello 1 a 10, principalmente tramite monete e materiali.
- Livello 5: salto di danno più significativo e modifica estetica visibile.
- Livello 10: ulteriore salto di danno e trasformazione estetica più marcata, con dettagli, rune, finiture o effetti coerenti con l'arma.
- I livelli 5 e 10 richiedono anche un materiale speciale. Gli effetti aggiuntivi sono principalmente estetici; non devono creare power creep eccessivo.
# 8. Economia e ricompense
- Nemici normali: principalmente XP e monete; possibilità di drop di equipaggiamento/materiali.
- Miniboss: ricompense superiori e materiali/oggetti speciali.
- Boss: ricompense maggiori e oggetti unici, con drop garantiti o controllati.
- XP, monete, costi di livello, drop rate e materiali sono parametri da definire tramite test, non valori arbitrari.
# 9. Cooperativa
- Modalità scelta all'inizio: campagna single player oppure sessione/campagna cooperativa da 2 a 4 giocatori; non si cambia modalità a metà campagna.
- Progressione del personaggio condivisa/allineata: quando un giocatore sale di livello, il livello degli altri partecipanti viene mantenuto allineato secondo la regola di progressione condivisa.
- XP e monete per giocatore vengono ridotte in base al numero di partecipanti per mantenere una velocità di progressione bilanciata.
- Drop ordinari di nemici normali assegnati al giocatore che effettua l'uccisione.
- Ricompense di boss e miniboss distribuite a tutti i partecipanti.
- Se un giocatore muore, ritorna al checkpoint e deve recuperare i propri XP non spesi; gli altri giocatori non muoiono automaticamente.
- Le regole di condivisione di equipaggiamento e progressione devono essere implementate in modo coerente e anti-duplicazione.
# 10. UX, salvataggi e checkpoint
- Checkpoint usati per respawn, ripristino e cambio dei Chip.
- Cambio Chip consentito soltanto ai checkpoint.
- Salvataggio persistente di progressione, inventario, Chip, armi, potenziamenti e stato della campagna.
- UI leggibile per Vita, Vigore, Mana, abilità, Ultimate, XP, monete e stato dei Chip.
# 11. Principi di bilanciamento e qualità
- Nessuna build deve dominare tutte le altre; ogni configurazione deve avere vantaggi e compromessi.
- Le combo rapide e pesanti devono avere danno totale, DPS, rischio e finestre di vulnerabilità bilanciati.
- Le Ultimate devono essere spettacolari ma limitate da cooldown, risorsa o condizioni di utilizzo da definire.
- La cooperativa non deve accelerare eccessivamente la progressione né rendere i boss banali.
- I contenuti secondari avanzati saranno sviluppati dopo la campagna principale e i sistemi fondamentali.
# 12. Decisioni ancora aperte
- Nome ufficiale del gioco e nomi definitivi dei Chip/fusioni.
- Numero definitivo di abilità attive contemporanee (una o due) e regole precise di cooldown/costo.
- Valori numerici di attributi, XP, mana, danni, cooldown, drop e scaling dei nemici.
- Numero e identità dei boss, corrispondenze con persone della vita del protagonista e ordine narrativo dei mondi.
- Dettagli precisi delle animazioni, hitbox, finestre di parry e finisher.
- Regole finali per progressione condivisa, scaling dei boss e ricompense in cooperativa.
- Dettagli di piattaforme, requisiti minimi PC, target FPS e networking.
Fine del documento – Versione 0.1. Le sezioni numeriche e i contenuti non ancora confermati sono intenzionalmente marcati come parametri da validare.
