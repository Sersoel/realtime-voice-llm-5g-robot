# We're currently using Whisper as our STT. 
# TODO: However, its lower accuracy motivates us to find an alternative model that is better supported by our PC.

import whisper
import time
import warnings
import sounddevice as sd
from scipy.io.wavfile import write
import os
import webrtcvad
import numpy as np

#---------------------------------------------------------------------------------------------------------------------------
# This is the function used for the STT.
#---------------------------------------------------------------------------------------------------------------------------
def stt(usage):
    # Log used for the CSV file for real time resources monitoring
    usage["event"].append("Starting STT")

    # Recording setup
    SAMPLE_RATE = 16000  # Sample rate required by webrtcvad
    FRAME_DURATION_MS = 30  # Frame duration in milliseconds
    FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION_MS / 1000)  # Frame size in samples
    FILENAME = "temp_recording.wav"  # Temporary audio file

    # Whisper model loading
    model = whisper.load_model("tiny")

    # Ignore warnings
    warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

    # Initialize VAD
    vad = webrtcvad.Vad()
    vad.set_mode(1)  # Set aggressiveness mode (0-3)

    # Define the function to record audio from microphone
    def record_audio():
        """ Record microphone audio until silence is detected """
        print("\nStart recording... Say something!")
        # Wait one second before recording
        time.sleep(1)
        recording = []
        silence_frames = 0
        max_silence_frames = 10  # Number of silence frames to stop recording

        with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype='int16', blocksize=FRAME_SIZE) as stream:
            while True:
                frame, _ = stream.read(FRAME_SIZE)
                recording.append(frame)
                is_speech = vad.is_speech(frame.tobytes(), SAMPLE_RATE)
                if not is_speech:
                    silence_frames += 1
                else:
                    silence_frames = 0

                if silence_frames >= max_silence_frames:
                    print("Recording completed")
                    break

        recording = np.concatenate(recording, axis=0)
        write(FILENAME, SAMPLE_RATE, recording)
        return FILENAME

    # Record audio from microphone
    audio_file = record_audio()
    
    # Audio transcription
    result = model.transcribe(audio_file)

    # TODO: Create a prompt with all messages!
    # Print the transcription
    print("\nDetected language: " + result["language"])
    print("\nAudio transcription: " + result["text"])

    # Remove the temporary audio file
    os.remove(audio_file)

    # Log used for the CSV file for real time resources monitoring
    usage["event"].append(f"Ending STT. Request: {result['text']}")

    # Return the output (text and language) for the LLM
    return result["text"], result["language"]