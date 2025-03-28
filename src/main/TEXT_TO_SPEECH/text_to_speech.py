# We're using gTTS, a Google's implementation of TTS, which support both English and Italian (now we're setting the language with a variable but we should receive the correct language from STT).

# ---------------------------------
# IMPORTANT - READ BEFORE RUNNING:|
# --------------------------------- 
# If we want to receive the stt() output correctly we need to add 'return result['text']' in the speech_to_text.py (also, do the same for the language)

import time
import threading
import contextlib
import numpy as np
import sounddevice as sd
from scipy.io import wavfile
from gtts import gTTS
import shutil
import torch
import sys
import os
import string
import subprocess
from googletrans import Translator  # Import Google Translate API

# Add the main folder (src) to the Python search path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from SPEECH_TO_TEXT.speech_to_text import stt  # Import the stt function from the speech_to_text.py module

translator = Translator()  # Initialize the translator

def translate_text(text, target_language):
    """Translate text into the target language."""
    try:
        translated = translator.translate(text, dest=target_language)
        return translated.text
    except Exception as e:
        print(f"Translation error: {e}")
        return text  # If translation fails, return the original text

# Function that handles text-to-speech conversion
def text_to_speech(response, language):
    start = time.time()

    # Create the audio file using gTTS
    tts = gTTS(text=response, lang=language)
    output_audio = "/home/chiaberta/se24-p23/src/main/TEXT_TO_SPEECH/output.mp3"
    tts.save(output_audio)

    # Convert the MP3 file in WAV (gTTS generates MP3)
    os.system(f"ffmpeg -i {output_audio} {output_audio.replace('.mp3', '.wav')}")
    output_audio_wav = output_audio.replace('.mp3', '.wav')

    # Load the file audio WAV
    sample_rate, audio_data = wavfile.read(output_audio_wav)

    if len(audio_data.shape) > 1:
        audio_data = np.mean(audio_data, axis=1)

    print("\nPlaying audio...")
    sd.play(audio_data, samplerate=sample_rate)

    end = time.time()
    length = end - start

    sd.wait()
    # Remove both audio files
    os.remove(output_audio)
    os.remove(output_audio_wav)
    print("Playback completed.")

# Function to get user response with a timeout
def get_user_response_with_timeout(timeout=20):
    response = None

    def get_response():
        nonlocal response
        try:
            response = stt()  # Now calling the stt function from speech_to_text.py
            print(f"stt() returned: {response}") # Debug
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
def ask_user_satisfaction(language):
    """Ask the user if they are satisfied with the response."""
    response = get_user_response_with_timeout(timeout=20)

    if not response or response.strip() == "":
        print(f"User response (cleaned): {response}")
        text_to_speech(translate_text("I didn't hear your response in time. Please respond quickly next time.", language), language)
        return

    response = response.strip().lower().translate(str.maketrans('', '', string.punctuation))
    yes_translated = translate_text("yes", language).lower()
    no_translated = translate_text("no", language).lower()

    if response == yes_translated:
        text_to_speech(translate_text("Ok, do you need something else?", language), language)
        handle_follow_up(language)
    elif response == no_translated:
        text_to_speech(translate_text("Ok, tell me again!", language), language)
        return subprocess.run(["python", "main.py"])  # Ask for another response
    else:
        text_to_speech(translate_text("I didn't understand. Yes or No?", language), language)
        return ask_user_satisfaction(language)

def handle_follow_up(language):
    """Handle follow-up interactions."""
    follow_up_response = get_user_response_with_timeout(timeout=20)

    if not follow_up_response or follow_up_response.strip() == "":
        print(f"User response (cleaned): {follow_up_response}")
        text_to_speech(translate_text("I didn't hear your response in time. Please respond quickly next time.", language), language)
        return

    follow_up_response = follow_up_response.strip().lower().translate(str.maketrans('', '', string.punctuation))
    yes_translated = translate_text("yes", language).lower()
    no_translated = translate_text("no", language).lower()

    if follow_up_response == yes_translated:
        text_to_speech(translate_text("Great! Tell me more.", language), language)
        return subprocess.run(["python", "main.py"])  # Ask for another response
    elif follow_up_response == no_translated:
        text_to_speech(translate_text("Alright, have a great day!", language), language)
        return
    else:
        text_to_speech(translate_text("I didn't understand. Please answer with Yes or No.", language), language)
        return handle_follow_up(language)
