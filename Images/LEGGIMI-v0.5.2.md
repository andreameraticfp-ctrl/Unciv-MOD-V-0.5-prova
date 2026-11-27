# Aggiornamento grafico ponti v0.5.2 (APK per GitHub Actions)

Questa revisione modifica **SOLO LA GRAFICA** rispetto al motore che ha superato il collaudo della v0.5.1.
I 15 ponti hanno estremi matematicamente fissati nei centri dei sei lati delle caselle esagonali.
L'acqua rimane disegnata da Unciv perché gli sprite usano trasparenza.

## Installazione nel tuo repository già esistente
1. Conserva il repository GitKraken `Unciv MOD V 0.5 prova` e una copia dei salvataggi.
2. Estrai questo ZIP.
3. Copia il **contenuto** nelle cartelle del repository omonime, sovrascrivendo i file.
   Il pacchetto completo contiene tutte le risorse ma **solo 34 file sono differenti dalla v0.5.1**: i 30 sprite dei ponti, `game.png`, `engine/prepara_build.py`, il workflow GitHub e questa nota.
4. In GitKraken: Stage All → Commit → Push.
5. Sul sito GitHub apri Actions: la build `Compila Unciv Ponti v0.5.2 TEST (APK)` si avvia da sola.
6. Quando è verde, scarica l'artifact `Unciv-Ponti-ENGINE-v0.5.2-APK`, estrai lo ZIP e installa l'APK.

Questa variante usa un **applicationId separato** (`com.unciv.pontiedistretti.v052`) e quindi non sostituisce né l'Unciv ufficiale né il test v0.5.1. All'avvio carica la stessa mod integrata nell'APK.

## Cosa provare
- Ponte `Ponte marino` orizzontale fra due coste.
- Ponte `Ponte marino diagonale NE-SO` fra costa e ponte.
- Ponte `Ponte marino curva NE-E` (curva fra lati adiacenti).
- Fare uno screenshot dell'ultimo ponte montato: in particolare i punti in cui tocca i confini dell'esagono.
- Confermare che rimangono movimento terrestre, navi e blocco della fondazione di città.

**Non è garantito** che il rendering nel tileset Unciv riproduca esattamente le coordinate dello schema: questa è la prima prova calibrata e la verifica del gioco sarà decisiva.
