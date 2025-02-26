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

# TODO 1: fix the audio is too short

# Recording setup
SAMPLE_RATE = 18000  # Sample rate required by Whisper
DURATION = 5         # Recoridng duration in seconds
FILENAME = "temp_recording.wav" # Temporary audio file

# Whisper model loading
model = whisper.load_model("tiny")

# Ignore warnings
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

def record_audio(duration, sample_rate):
    """ Record microphone audio """
    print("\nStart recording... Say something!")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
    sd.wait()  # Wait until recording is finished
    print("Recording completed")

    # Save the recorded audio to a temporary wav file
    write(FILENAME, sample_rate, recording)
    return FILENAME

#while True:
# Record audio from microphone
audio_file = record_audio(DURATION, SAMPLE_RATE)

start = time.time()

# Audio transcription
result = model.transcribe(audio_file)

end = time.time()
length = end - start

# Print the transcription
print("\nDetected language: " + result["language"])
print("\nAudio transcription: " + result["text"])
print(f"\nTime required: {length:.2f} secondi")

# Remove the temporary audio file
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