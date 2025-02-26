import whisper
import time
import warnings


model = whisper.load_model("tiny")

warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

start = time.time()

result = model.transcribe("/home/lorenzo/Code/SE-PROJECT/Files/Record4.mpeg")

end = time.time()
length = end - start

print("\nLanugaggio riconosciuto: " + result["language"])
print("\nTrascrizione dell'audio:" + result["text"])
print(f"\nTempo impiegato: {length:.2f} secondi")



'''
import subprocess
import os

# Specifica il percorso del file audio
audio_file = "/home/lorenzo/Code/SE-PROJECT/Files/jfk.mp3"  # Puoi usare anche .wav, .m4a, ecc.

# Controlla se il file è in formato .wav, altrimenti lo converte
if not audio_file.endswith('.wav'):
    wav_file = audio_file.rsplit('.', 1)[0] + ".wav"
    print(f"Convertendo {audio_file} in {wav_file}...")
    subprocess.run(['ffmpeg', '-i', audio_file, '-ar', '16000', '-ac', '1', wav_file])
else:
    wav_file = audio_file

# Specifica il percorso dell'eseguibile di Whisper.cpp
whisper_executable = "/home/lorenzo/Code/SE-PROJECT/whisper.cpp/build/bin/whisper-cli"
model_path = "/home/lorenzo/Code/SE-PROJECT/whisper.cpp/models/ggml-tiny.bin"

# Comando per eseguire Whisper.cpp
command = [
    whisper_executable,
    "-m", model_path,
    "-f", wav_file,
    "-l", "en",    # Specifica la lingua (es. "it" per l'italiano)
    "-otxt",       # Output come testo puro
    "-t", "2"
]

# Esegui il comando e cattura l'output
print("\nTrascrizione in corso...")
result = subprocess.run(command, capture_output=True, text=True)

# Mostra la trascrizione sul terminale
print("\nTrascrizione dell'audio:")
print(result.stdout)
'''