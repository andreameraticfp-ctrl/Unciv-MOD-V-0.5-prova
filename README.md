PROTOTIPO SOLO PER CLIENT UNCIV KOTLIN MODIFICATO.

# Ponti e Distretti: prototipo ENGINE v0.5

## Stato reale
Questo è **codice sorgente + mod** per un fork personalizzato di Unciv. **Non è un APK**, non è installabile da solo nell'app Unciv ufficiale e non è stato compilato contro l'intero progetto Android. I file JSON e le immagini sono stati validati offline, ma il comportamento in partita deve ancora essere verificato. La v0.4 rimane la versione ufficiale del progetto dell'utente, da tenere separata.

## Nuovo approccio
- **Nessuna trasformazione Coast → Hill**: eliminati i 9 `NaturalWonder` e tutti i trigger `Turn this tile into ...`.
- La chiatta costruisce un miglioramento `Ponte marino...` sulla casella `Coast`; il motore modificato lo riconosce come ponte e imposta `RoadStatus.Road`.
- Unità terrestri: non vengono imbarcate sulla casella ponte. Le unità navali restano ammesse perché `isWater` rimane vero.
- Coloni: il controllo nativo `Tile.canBeSettled` continua a respingere il mare.
- Ferrovie: sul ponte esistente diventano possibili nella condizione speciale per Road/Railroad (il costruttore deve raggiungerlo).
- Strade: si usano le informazioni esistenti di `roadStatus`; un ponte appena costruito è già una strada.
- 15 forme grafiche, con le estremità collocate ai **centri dei lati** dell'esagono, su overlay trasparente. Scelta **manuale** nel menu della chiatta (non autotiling).
- Distretti, bonus portuale +2 Oro/+3 Cibo e chiatta con skin approvata preservati.

## Come applicare a un clone separato di Unciv sul PC
1. Duplica o clona il sorgente Unciv da https://github.com/yairm210/Unciv . Fai checkout di una versione compatibile e crea un nuovo branch.
2. Chiudi il gioco. Esegui `python engine/applica_patch.py PERCORSO_CLONE_UNCIV` (su Windows: `py engine\applica_patch.py C:\Percorso\Unciv`).
3. Copia i file dentro `Ponti-e-Distretti-ENGINE-TEST` nel repository della mod **solo per i test sul client modificato** e rigenera/ricarica l'atlante, se richiesto.
4. Compila il client Android del fork secondo le istruzioni del repository Unciv. La build può richiedere Android SDK, Gradle e download di dipendenze. Evita di disinstallare l'app ufficiale e fai il backup dei salvataggi. Per utilizzare entrambe le app occorre cambiare l'`applicationId` del fork e firmarlo separatamente.
5. Prova su partita nuova: attraversamento di terra prima di imbarco, traversata navale, fondazione città bloccata, strada e ferrovia riconosciute, altre unità, AI, salvataggio/caricamento, strada tra due città su ponte.

## Problemi ancora aperti e limiti del prototipo
- **Non compilato / non verificato su Android**: il codice è una patch mirata per i file upstream consultati il 26/11/2026. Un cambiamento upstream può richiedere aggiornare le ancore. Lo script rifiuta file difformi senza sovrascriverli.
- Non abbiamo verificato gli algoritmi secondari della rete capitale, dell'automazione dei lavoratori e del combattimento. I percorsi di movimento e costi sono stati integrati nei punti individuati, ma l'effetto completo richiede test reali.
- Il gioco ha slot separati per unità militari/civili, non un sistema universale per impilare una nave militare e un soldato militare sulla stessa casella. Questo prototipo riguarda il **transito**, non la presenza simultanea di due unità militari.
- Per aggiornare vecchi salvataggi con `Ponte ibrido` su collina serve una migrazione di salvataggio separata. **Usare una partita nuova**; la v0.5 non è retrocompatibile per quei ponti.
- I miglioramenti con `Irremovable` non possono essere rimossi facilmente senza regole aggiuntive.
- Il bonus +3 Cibo alle città collegate alla capitale resta quello della v0.4; l'esatto bonus fra qualsiasi coppia di città è ancora aperto.
- Non c'è ancora autotiling nativo: le 15 varianti sono selezionate dalla chiatta. La superficie dell'acqua è nativa e le 15 texture hanno alfa trasparente.

## File sorgente da patchare
- `core/src/com/unciv/logic/map/tile/Tile.kt`: identificazione ponte con mare conservato.
- `core/src/com/unciv/logic/map/tile/TileImprovementFunctions.kt`: autorizza Road/Railroad su ponte e registra la strada quando la chiatta costruisce.
- `core/src/com/unciv/logic/map/mapunit/MapUnit.kt`: disabilita imbarco sul ponte.
- `core/src/com/unciv/logic/map/mapunit/movement/UnitMovement.kt`: permette il passaggio terrestre.
- `core/src/com/unciv/logic/map/mapunit/movement/MovementCost.kt`: tratta la transizione ponte-terra come movimento terrestre.
- `core/src/com/unciv/logic/map/MapPathing.kt`: percorso di costruzione stradale attraverso ponti.

## Fonti upstream controllate
- https://raw.githubusercontent.com/yairm210/Unciv/master/core/src/com/unciv/logic/map/tile/Tile.kt
- https://raw.githubusercontent.com/yairm210/Unciv/master/core/src/com/unciv/logic/map/tile/TileImprovementFunctions.kt
- https://raw.githubusercontent.com/yairm210/Unciv/master/core/src/com/unciv/logic/map/mapunit/MapUnit.kt
- https://raw.githubusercontent.com/yairm210/Unciv/master/core/src/com/unciv/logic/map/mapunit/movement/UnitMovement.kt
- https://raw.githubusercontent.com/yairm210/Unciv/master/core/src/com/unciv/logic/map/mapunit/movement/MovementCost.kt
- https://raw.githubusercontent.com/yairm210/Unciv/master/core/src/com/unciv/logic/map/MapPathing.kt
