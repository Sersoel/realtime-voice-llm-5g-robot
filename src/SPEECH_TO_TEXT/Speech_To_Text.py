'''
# USING WHISPER TO CONVERT AN AUDIO IN TEXT
import whisper
import time
import warnings


model = whisper.load_model("tiny")

warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

start = time.time()

result = model.transcribe("/home/lorenzo/Code/SE_ProjectUniGeEricsson/src/tests/samples/Record4.mpeg")

end = time.time()
length = end - start

print("\nDetected language: " + result["language"])
print("\nAudio transcription: " + result["text"])
print(f"\nTime required: {length:.2f} seconds")
'''

import whisper
import time
import warnings
import sounddevice as sd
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
# USING Whisper.cpp
import subprocess
import os

# Specify the path to the audio file
audio_file = "/home/lorenzo/Code/SE-PROJECT/Files/jfk.mp3"  # You can also use .wav, .m4a, etc.

# Check if the file is in .wav format, otherwise convert it
if not audio_file.endswith('.wav'):
    wav_file = audio_file.rsplit('.', 1)[0] + ".wav"
    print(f"Converting {audio_file} to {wav_file}...")
    subprocess.run(['ffmpeg', '-i', audio_file, '-ar', '16000', '-ac', '1', wav_file])
else:
    wav_file = audio_file

# Specify the path to the Whisper.cpp executable
whisper_executable = "/home/lorenzo/Code/SE-PROJECT/whisper.cpp/build/bin/whisper-cli"
model_path = "/home/lorenzo/Code/SE-PROJECT/whisper.cpp/models/ggml-tiny.bin"

# Command to run Whisper.cpp
command = [
    whisper_executable,
    "-m", model_path,
    "-f", wav_file,
    "-l", "en",    # Specify the language (e.g., "it" for Italian)
    "-otxt",       # Output as plain text
    "-t", "2"
]

# Execute the command and capture the output
print("\nTranscription in progress...")
result = subprocess.run(command, capture_output=True, text=True)

# Display the transcription in the terminal
print("\nAudio transcription:")
print(result.stdout)
'''
