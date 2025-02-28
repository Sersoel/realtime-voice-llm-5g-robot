#TODO: POTREMMO AGGIUNGERE UNA SEZIONE PER I TEST "FALLITI": whisper.ccp, mBERT, F5-TTS, altri modelli di llama.cpp

### Test Eseguiti  

1. **Utilizzo di Whisper OpenAI per Speech-to-Text (STT)**  
   Abbiamo testato **Whisper di OpenAI** per la conversione da parlato a testo (STT) utilizzando uno script Python. Il test è stato condotto su **audio già registrati**, verificando l'accuratezza della trascrizione in diverse lingue. Inoltre, abbiamo misurato il **tempo medio di elaborazione**, eseguendo **10 test** su due modelli differenti: **tiny** e **tiny.en**.  
   - **tiny** si è rivelato più efficace, poiché è in grado di rilevare automaticamente la lingua.  
   - **tiny.en** invece è ottimizzato solo per l'inglese, risultando meno versatile.  
   - [Whisper OpenAI](https://github.com/openai/whisper)  

2. **Speech-to-Text in Tempo Reale**  
   Abbiamo testato la **trascrizione in tempo reale**, utilizzando input audio acquisito direttamente dal microfono. Questo ci permetterà di valutare le capacità di Whisper nella gestione di flussi audio continui e di esplorarne le potenzialità per applicazioni interattive.

```bash
pip install sounddevice
pip install scipy
pip install openai-whisper

(uv add instead of pip install)
```

4. **Text-To-Speech (TTS)**  
   Per la sintesi vocale, abbiamo utilizzato **Coqui TTS**. Dopo alcuni test, abbiamo constatato che la soluzione **F5-TTS (web interface)** non fosse la più adatta alle nostre esigenze.  
   - [Coqui](https://github.com/coqui-ai/TTS)
```bash
pip install TTS
pip install sounddevice
```

5. **Large Language Models (LLM)**  
   Abbiamo testato diversi **modelli di linguaggio avanzati (LLM)** per la generazione di testo:  
   - **API di ChatGPT**: Abbiamo effettuato test utilizzando l'API di OpenAI per la generazione e l'elaborazione del testo.  
   - **LLaMA 3 (Meta-Llama-3-8B-Instruct-GGUF)** - [llama.cpp](https://github.com/ggerganov/llama.cpp), [Meta-Llama-3-8B-Instruct-GGUF](https://huggingface.co/QuantFactory/Meta-Llama-3-8B-Instruct-GGUF): Testato in locale con `llama.cpp`, ha mostrato buone prestazioni nella comprensione delle richieste, sebbene il tempo di elaborazione fosse relativamente elevato.  
   - **Mistral (Mistral-7B-chat-finetune-veechan-GGUF)** - [Mistral-7B-chat-finetune-veechan-GGUF](https://huggingface.co/QuantFactory/Mistral-7b-chat-finetune-veechan-GGUF): Abbiamo testato questa variante ottimizzata per il dialogo, con risultati promettenti nella generazione di risposte coerenti.
```bash
uv add ninja
uv add git+https://github.com/ggerganov/llama.cpp
uv add wget
wget -O Meta-Llama-3-8B-Instruct.Q4_K_M.gguf https://huggingface.co/QuantFactory/Meta-Llama-3-8B-Instruct-GGUF/resolve/main/Meta-Llama-3-8B-Instruct.Q4_K_M.gguf
wget -O Mistral-7b-chat-finetune-veechan.Q4_K_M.gguf https://huggingface.co/QuantFactory/Mistral-7b-chat-finetune-veechan-GGUF/resolve/main/Mistral-7b-chat-finetune-veechan.Q4_K_M.gguf
```
   - **mBERT**: Abbiamo provato anche **mBERT** (Multilingual BERT), ma il modello non ha funzionato correttamente nei nostri test.  
