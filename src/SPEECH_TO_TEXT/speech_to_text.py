import whisper
import time
import warnings
import sounddevice as sd
from scipy.io.wavfile import write
import os

# TODO 1: fix the audio is too short

def stt():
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