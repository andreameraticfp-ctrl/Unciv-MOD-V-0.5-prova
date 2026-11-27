# Unciv Ponti e Distretti: compilazione automatica per Android

**STATO REALE:** Questo archivio contiene la mod e gli script di compilazione per GitHub Actions. Non contiene un APK già compilato. Il codice Kotlin è un prototipo non ancora collaudato in gioco. La build potrebbe segnalare errori da correggere.

## Operazioni con GitKraken (repository già esistente)
1. Conserva una copia della vecchia mod e dei salvataggi.
2. Estrai questo ZIP sul PC. Copia il SUO CONTENUTO (inclusa la cartella nascosta `.github`) nella cartella del repository GitKraken, sostituendo i vecchi file della mod. NON copiare la cartella esterna.
3. GitKraken: **Stage All → Commit → Push**.
4. Apri il repository su github.com, scheda **Actions**, scegli **Compila Unciv Ponti TEST (APK)**. Se non parte automaticamente, premi **Run workflow** (ramo main).
5. Se la compilazione riesce, apri il job completato e in basso, sezione **Artifacts**, scarica `Unciv-Ponti-ENGINE-v0.5-APK`. Estrai lo ZIP di GitHub: al suo interno dovrebbe esserci un file `.apk`.
6. Trasferisci l'APK al Redmi 13 e installalo **solo se la build è riuscita**. Il pacchetto di prova è `com.unciv.pontiedistretti`, diverso da Unciv ufficiale. Dovrebbe apparire come **Unciv Ponti TEST**. Se Android chiede conferma per installare app da fonte esterna, verifica l'origine dell'APK prima di autorizzare.
7. Nel client di prova crea una partita NUOVA e seleziona **Ponti-e-Distretti-ENGINE-TEST** fra le mod. La mod è preinclusa nell'APK. Non usare i vecchi salvataggi con ponti ibridi come colline.

## Requisiti e limiti
- Sorgente Unciv fissato al commit **4a3cae2f424e88216adcb3521f16ec38418d3bef**, corrispondente a Unciv 5.0.3.
- La patch agisce su 6 file Kotlin di logica del ponte. Il caricatore Android installa la mod incorporata. Non cambia il codice del vecchio APK.
- Questa procedura dipende da GitHub Actions, connessione e disponibilità di Gradle/Android SDK. Non ho eseguito la compilazione Android in questo ambiente, perché SDK e accesso al repository sorgente non sono disponibili.
- Un APK debug non è firmato dagli autori di Unciv; la versione di prova deve restare separata dall'originale.
- Il ponte è ancora sperimentale: transito delle unità, imbarchi, ferrovia e connessioni richiedono test reali; il conflitto fra unità navali e terrestri sulla stessa casella non è stato risolto completamente.
- Le 15 forme sono ancora selezionate dalla chiatta e non auto-orientate. Il bonus +3 alimentare può seguire il collegamento alla capitale, non qualsiasi coppia di città.
- Il progetto Unciv originale è open source, soggetto alle sue licenze. Per distribuire il fork, mantenere attribuzioni e offrire i sorgenti modificati (lo script della patch è incluso).

## In caso di fallimento della build
Apri **Actions → run fallito → step rosso** e copia il messaggio d'errore. Gli errori di compilazione Kotlin o di ancore sorgente non vanno risolti installando o sostituendo l'APK originale.

Riferimenti: https://github.com/yairm210/Unciv e https://yairm210.github.io/Unciv/Developers/Building-Locally/
