# Here the TTS class is implemented. It is used to convert text to speech


### COQUI ###

import torch
from TTS.api import TTS
from scipy.io import wavfile
import numpy as np
import sounddevice as sd
import os
import time
import logging
import contextlib
import sys
import warnings


# TODO: retrieve the correct language and then pass it to the tts function

# Reindirizza stderr a /dev/null per evitare qualsiasi output dalla libreria C++
#sys.stderr = open(os.devnull, 'w')

# Create a sample of a string(str class)
sample_phrase = "It's a wonderful day!"

# Get device
device = "cuda" if torch.cuda.is_available() else "cpu"

# Define the model
model = "tts_models/multilingual/multi-dataset/your_tts"

start = time.time()

with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
    tts = TTS(model).to(device)

# Init TTS
# tts = TTS(model).to(device)

output_audio = "/home/lorenzo/Code/SE-PROJECT/SE_ProjectUniGeEricsson/src/TEXT_TO_SPEECH/output.wav"

# Run TTS
# Speaker_wav parameter is used to choose a voice with which reproduce the output audio
#wav = tts.tts(text=sample_phrase, speaker_wav="/home/lorenzo/Code/SE_ProjectUniGeEricsson/src/tests/samples/Record3.mp3", language="en")
# Text to speech to a file
#tts.tts_to_file(text=sample_phrase, language="en", speaker=tts.speakers[1], file_path=output_audio)

with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
    tts.tts_to_file(text=sample_phrase, language="en", speaker=tts.speakers[1], file_path=output_audio)

# Ripristina sys.stderr dopo la conversione
sys.stderr = sys.__stderr__


# Play the audio
# Legge il file audio appena generato
sample_rate, audio_data = wavfile.read(output_audio)

# Se l'audio è stereo, convertilo in mono
if len(audio_data.shape) > 1:
    audio_data = np.mean(audio_data, axis=1)

# Riproduce l'audio
print("\nRiproduzione in corso...")
sd.play(audio_data, samplerate=14000)

end = time.time()
length = end - start

sd.wait()  # Attende la fine della riproduzione
# Remove the file audio
os.remove(output_audio)
print("Riproduzione completata.")

print(f"\nTempo impiegato: {length:.2f} secondi")
