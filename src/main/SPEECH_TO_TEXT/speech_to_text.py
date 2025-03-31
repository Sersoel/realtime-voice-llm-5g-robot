import whisper
import time
import warnings
import sounddevice as sd
from scipy.io.wavfile import write
import os
import webrtcvad # installed with pip install webrtcvad
import numpy as np
import sys
from datetime import datetime
import csv

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

def stt():
    from main import monitor_resources
    # Call function to monitor resources
    _, resources_consumption, _ = monitor_resources(interval=0.1)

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

    save_resource_data_to_csv(resources_consumption)

    return result["text"], result["language"]

def save_resource_data_to_csv(resource_data):
    from main import check_gpu, csv_file_path

    # Scrive i dati nel file CSV
    with open(csv_file_path, mode='w', newline='') as file:
        writer = csv.writer(file)

        # Scrivi l'intestazione del file CSV
        writer.writerow(["Time (seconds)", "CPU Usage (%)", "RAM Usage (MB)", "GPU Usage (%)"])

        if check_gpu():
            # Scrivi i dati riga per riga
            for i in range(len(resource_data["time"])):
                writer.writerow([resource_data["time"][i], 
                                resource_data["cpu"][i], 
                                resource_data["ram"][i],
                                resource_data["gpu"][i]
                                ])
        else:
           for i in range(len(resource_data["time"])):
                writer.writerow([resource_data["time"][i], 
                                resource_data["cpu"][i], 
                                resource_data["ram"][i]
                                ]) 
    return