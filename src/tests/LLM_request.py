from llama_cpp import Llama

# Carica il modello Llama (sostituisci il percorso con quello corretto)
model_path = "/home/lorenzo/Code/SE-PROJECT/SE_ProjectUniGeEricsson/mistral-7B.Q4_K_M.gguf"
llm = Llama(model_path=model_path)

# Richiesta di input dall'utente
input_text = input("Inserisci una domanda o una richiesta: ")

# Esecuzione della richiesta LLM
response = llm(input_text, max_tokens=50, stop=["\n"], echo=True)

# Stampa della risposta
print("Risposta Llama:", response['choices'][0]['text'])
