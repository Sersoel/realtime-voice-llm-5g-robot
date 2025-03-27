from llama_cpp import Llama
import time

def get_local_response(request):
    # Carica il modello Llama (sostituisci il percorso con quello corretto)
    model_path = "/home/lorenzo/Code/SE-PROJECT/se24-p23/src/main/LLM_REQUEST/Meta-Llama-3-8B-Instruct.Q4_K_M.gguf"
    llm = Llama(model_path=model_path)

    start = time.time()
    # Esecuzione della richiesta LLM
    response = llm(request, max_tokens=100, temperature=0.8, stop=["\n"])

    end = time.time()
    length = end - start
    print("Tempo di esecuzione:", length)

    # Stampa della risposta
    print("Risposta Llama:", response['choices'][0]['text'])
