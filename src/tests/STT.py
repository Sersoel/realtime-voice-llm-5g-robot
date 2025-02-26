import whisper
import time
import warnings

'''
model = whisper.load_model("tiny")

warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

start = time.time()

result = model.transcribe("/home/lorenzo/Code/SE_ProjectUniGeEricsson/src/tests/samples/Record4.mpeg")

end = time.time()
length = end - start

print("\nLanugaggio riconosciuto: " + result["language"])
print("\nTrascrizione dell'audio:" + result["text"])
print(f"\nTempo impiegato: {length:.2f} secondi")
'''



import whisper
import time
import warnings
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import os

# Impostazioni della registrazione
SAMPLE_RATE = 16000  # Frequenza di campionamento richiesta da Whisper
DURATION = 5         # Durata della registrazione in secondi
FILENAME = "temp_recording.wav"  # Nome del file temporaneo

# Carica il modello Whisper
model = whisper.load_model("tiny")

# Ignora l'avviso su FP16 e CPU
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

def record_audio(duration, sample_rate):
    """ Record microphone audio """
    print("\nStart recording... Say something!")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
    sd.wait()  # Attende la fine della registrazione
    print("Recording completed")

    # Salva l'audio come file WAV
    write(FILENAME, sample_rate, recording)
    return FILENAME

#while True:
# Registra l'audio dal microfono
audio_file = record_audio(DURATION, SAMPLE_RATE)

# Inizia il timer per misurare il tempo di trascrizione
start = time.time()

# Trascrivi l'audio appena registrato
result = model.transcribe(audio_file)

# Ferma il timer e calcola il tempo impiegato
end = time.time()
length = end - start

# Stampa il risultato
print("\nDetected language: " + result["language"])
print("\nAudio transcription: " + result["text"])
print(f"\nTime required: {length:.2f} secondi")

# Rimuove il file temporaneo
os.remove(audio_file)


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