from llama_cpp import Llama
import time

def get_local_response():
    # Carica il modello Llama (sostituisci il percorso con quello corretto)
    model_path = "/home/lorenzo/Code/SE-PROJECT/SE_ProjectUniGeEricsson/src/LLM_REQUEST/models/Meta-Llama-3-8B-Instruct.Q4_K_M.gguf"
    llm = Llama(model_path=model_path)

    # Richiesta di input dall'utente
    input_text = input("Inserisci una domanda o una richiesta: ")

    start = time.time()
    # Esecuzione della richiesta LLM
    response = llm(input_text, max_tokens=100, temperature=0.8, stop=["\n"])

    end = time.time()
    length = end - start
    print("Tempo di esecuzione:", length)

    # Stampa della risposta
    print("Risposta Llama:", response['choices'][0]['text'])
