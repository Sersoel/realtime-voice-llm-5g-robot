# Here we're using Coqui, an implementation of TTS, which does not support the Italian language. For this reason our implementation is totally in english ("en").
# We're looking for a new TTS.
# We tried another Coqui's model, the xtts_v2's model, but it doesn't work.

# IMPORTANT - READ BEFORE RUNNING: If we want to receive the stt() output correctly we need to add 'return result['text']' in the speech_to_text.py (also, do the same for the language)

import time
import threading
import contextlib
import numpy as np
import sounddevice as sd
from scipy.io import wavfile
from TTS.api import TTS
import shutil
import torch
import sys
import os
import string

# Add the main folder (src) to the Python search path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from SPEECH_TO_TEXT.speech_to_text import stt  # Import the stt function from the speech_to_text.py module


# Function that handles text-to-speech conversion
def text_to_speech(response, language):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = "tts_models/multilingual/multi-dataset/your_tts"

    start = time.time()

    with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
        tts = TTS(model).to(device)

    output_audio = "/home/chiaberta/se24-p23/src/TEXT_TO_SPEECH/output.wav"

    with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
        tts.tts_to_file(text=response, language=language, speaker=tts.speakers[1], file_path=output_audio)

    sys.stderr = sys.__stderr__

    sample_rate, audio_data = wavfile.read(output_audio)

    if len(audio_data.shape) > 1:
        audio_data = np.mean(audio_data, axis=1)

    print("\nPlaying audio...")
    sd.play(audio_data, samplerate=14000)

    end = time.time()
    length = end - start

    sd.wait()
    os.remove(output_audio)
    print("Playback completed.")

# Function to get user response with a timeout
def get_user_response_with_timeout(timeout=10):
    response = None

    def get_response():
        nonlocal response
        try:
            response = stt()  # Now calling the stt function from speech_to_text.py
        except Exception as e:
            print(f"Error during speech recognition: {e}")
            response = None

    response_thread = threading.Thread(target=get_response)
    response_thread.start()

    response_thread.join(timeout)

    if response is None:
        print("Timeout! No response received in time.")
        return None

    return response

# Function to ask the user about their satisfaction
def ask_user_satisfaction():
    response = get_user_response_with_timeout(timeout=10)

    if not response or response.strip() == "":
        print(f"User response (cleaned): {response}")  # Debug
        text_to_speech("I didn't hear your response in time. Please respond quickly next time.", "en")
        return

    # Clean the response
    response = response.strip().lower().translate(str.maketrans('', '', string.punctuation))

    if response == "yes":
        return
    elif response == "no":
        text_to_speech("Ok, tell me again!", "en") 
        return main()
    else:
        text_to_speech("I didn't understand. Yes or No?", "en")
        return ask_user_satisfication()

# Main function to control the flow
def main():
    response_text = "Hi, the sun is yellow." # We're simulating the LLM's first answer. We can also give the possibility to the user to insert it as follow:
    # response_text = input("Simul resp LLM: ")
    text_to_speech(response_text, "en")

    if response_text.strip().endswith("?"):
        stt()  # Pass the input to the stt function, but here we need to check if it's another question or not from the user. If it's a question, LLM should intervene, otherwise TTS (immediately with the question if the user is satisfied).
    else:
        text_to_speech("Are you satisfied with my answer?", "en")
        ask_user_satisfaction()

if __name__ == "__main__":
    main()