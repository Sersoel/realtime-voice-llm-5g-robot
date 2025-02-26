(Abbiamo provato anche whisper.cpp ma non lo abbiamo ottimizzato - funziona ma la lingua viene selezionata ancora manualmente)

### Test Eseguiti

1. **Utilizzo di Whisper OpenAI per Speech-to-Text (STT)**  
   Abbiamo testato Whisper OpenAI per la conversione da parlato a testo (STT) utilizzando un semplice script in Python. L'approccio prevedeva l'uso di **audio già registrati**, testando diverse lingue per valutare l'accuratezza della trascrizione. Inoltre, abbiamo misurato il **tempo medio** necessario per completare la trascrizione, eseguendo **10 test** su due modelli differenti: **tiny** e **tiny.en**. Tra i due, il modello **tiny** si è rivelato il più efficace, poiché è in grado di rilevare automaticamente la lingua corretta, mentre **tiny.en** è limitato esclusivamente alla lingua inglese.

2. **Prossimi Passi: Speech-to-Text in Tempo Reale**  
   Il prossimo obiettivo è quello di testare la **trascrizione live**, utilizzando l'input audio proveniente dal microfono in tempo reale. Questo ci permetterà di valutare le capacità di Whisper nella gestione di flussi audio continui e di esplorare le sue potenzialità per applicazioni interattive.
