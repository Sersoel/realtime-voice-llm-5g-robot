# Here the TTS implementation using Coqui. It is used to convert text to speech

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

# Redirect stderr to /dev/null to avoid any output from the C++ library
#sys.stderr = open(os.devnull, 'w')

# Create a sample of a string (str class)
sample_phrase = "It's a wonderful day!"

# Get device
device = "cuda" if torch.cuda.is_available() else "cpu"

# Define the model
model = "tts_models/multilingual/multi-dataset/your_tts"

start = time.time()

# Suppress stdout and stderr while initializing TTS
with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
    tts = TTS(model).to(device)

# Init TTS
# tts = TTS(model).to(device)

output_audio = "/home/lorenzo/Code/SE-PROJECT/SE_ProjectUniGeEricsson/src/TEXT_TO_SPEECH/output.wav"

# Run TTS
# Speaker_wav parameter is used to choose a voice with which to reproduce the output audio
#wav = tts.tts(text=sample_phrase, speaker_wav="/home/lorenzo/Code/SE_ProjectUniGeEricsson/src/tests/samples/Record3.mp3", language="en")
# Text to speech to a file
#tts.tts_to_file(text=sample_phrase, language="en", speaker=tts.speakers[1], file_path=output_audio)

# Suppress stdout and stderr while generating the speech
with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
    tts.tts_to_file(text=sample_phrase, language="en", speaker=tts.speakers[1], file_path=output_audio)

# Restore sys.stderr after the conversion
sys.stderr = sys.__stderr__

# Play the audio
# Read the generated audio file
sample_rate, audio_data = wavfile.read(output_audio)

# If the audio is stereo, convert it to mono
if len(audio_data.shape) > 1:
    audio_data = np.mean(audio_data, axis=1)

# Play the audio
print("\nPlaying audio...")
sd.play(audio_data, samplerate=14000)

end = time.time()
length = end - start

sd.wait()  # Wait for playback to finish
# Remove the audio file
os.remove(output_audio)
print("Playback completed.")

print(f"\nTime required: {length:.2f} seconds")
