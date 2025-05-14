# We're using gTTS, a Google's implementation of TTS, which support both English and Italian (we should receive the correct language from STT).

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

# Add the main folder (src) to the Python search to save a temporary audio in the folder to reproduce the audio
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from SPEECH_TO_TEXT.speech_to_text import stt

#---------------------------------------------------------------------------------------------------------------------------
# Define the library and the function to translate the default phrases written in English in the code, making them compatible 
# with the detected language.
#---------------------------------------------------------------------------------------------------------------------------
from deep_translator import GoogleTranslator
def translate_text(text, target_language):
    """Translate text into the target language."""
    try:
        translated = GoogleTranslator(source='auto', target=target_language).translate(text)
        return translated
    except Exception as e:
        print(f"Translation error: {e}")
        return text

#---------------------------------------------------------------------------------------------------------------------------
# Function that handles text-to-speech conversion.
#---------------------------------------------------------------------------------------------------------------------------
def text_to_speech(response, language, usage):       
    usage["event"].append(f"Starting TTS (function): {response}")

    # Create the audio file using gTTS
    tts = gTTS(text=response, lang=language)
    output_audio = os.path.join(os.path.dirname(__file__), "output.mp3")
    # print(f"Path output file: {output_audio}")
    tts.save(output_audio)

    # Convert the MP3 file in WAV (gTTS generates MP3)
    # os.system(f"ffmpeg -i {output_audio} {output_audio.replace('.mp3', '.wav')}")
    try:
        subprocess.run(
            ["ffmpeg", "-i", output_audio, output_audio.replace('.mp3', '.wav')],
            stdout=subprocess.DEVNULL,  
            stderr=subprocess.DEVNULL,   
            check=True                  
        )
    except subprocess.CalledProcessError as e:
        print(f"Error in converting MP3 to WAV: {e}")
        return

    output_audio_wav = output_audio.replace('.mp3', '.wav')

    # Load the file audio WAV
    sample_rate, audio_data = wavfile.read(output_audio_wav)

    if len(audio_data.shape) > 1:
        audio_data = np.mean(audio_data, axis=1)

    print("\nPlaying audio...")
    sd.play(audio_data, samplerate=sample_rate)

    sd.wait()
    # Remove both temporary audio files
    os.remove(output_audio)
    os.remove(output_audio_wav)
    print("Playback completed.")
    usage["event"].append(f"Ending TTS: {response}")

#---------------------------------------------------------------------------------------------------------------------------
# Function to get user response with a timeout.
#---------------------------------------------------------------------------------------------------------------------------
def get_user_response_with_timeout(usage, timeout=30):
    response = None

    def get_response():
        nonlocal response
        try:
            response, _ = stt(usage)
            # print(f"stt() returned: {response}")  # Debug
        except Exception as e:
            print(f"Error during speech recognition: {e}")
            response = "ERROR" 

    response_thread = threading.Thread(target=get_response, daemon=True)
    response_thread.start()

    response_thread.join(timeout)

    if response is None or response == "ERROR":
        print("Timeout or error! No response received in time.")
        return None

    return response

#---------------------------------------------------------------------------------------------------------------------------
# It could be possible that the translator puts some accents that the speaker doesn't reconignise.
#---------------------------------------------------------------------------------------------------------------------------
import string
import subprocess
import unicodedata

def remove_accents(input_str):
    """Removes accents from a string."""
    nfkd_form = unicodedata.normalize('NFKD', input_str)
    return ''.join([c for c in nfkd_form if not unicodedata.combining(c)])
#---------------------------------------------------------------------------------------------------------------------------
# Functions to sanitize the answers.
#---------------------------------------------------------------------------------------------------------------------------
def normalize(text):
    """Lowercase, remove accents and punctuation from text."""
    text = remove_accents(text.strip().lower())
    return text.translate(str.maketrans('', '', string.punctuation))

def match_response(response, language):
    """Check if user response is affirmative or negative."""
    normalized_words = [normalize(w) for w in response.split()]

    # Translated and normalized "yes" and "no"
    yes_word = normalize(translate_text("yes", language))
    no_word = normalize(translate_text("no", language))

    # Synonym fallback lists
    yes_synonyms = {yes_word, "si", "sì", "ok", "va bene", "certo"}
    no_synonyms = {no_word, "no", "non credo", "no grazie", "assolutamente no"}

    if any(word in yes_synonyms for word in normalized_words):
        return "yes"
    elif any(word in no_synonyms for word in normalized_words):
        return "no"
    else:
        return "unknown"
#---------------------------------------------------------------------------------------------------------------------------
# Function to ask the user about their satisfaction.
#---------------------------------------------------------------------------------------------------------------------------
def ask_user_satisfaction(language, usage):
    from main.main import start_conversation, stop_flag, monitor_thread

    response = get_user_response_with_timeout(usage, timeout=30)
    usage["event"].append(f"Are the user satisfied? (answer from STT): {response}")

    if not response:
        translated = translate_text("I didn't hear your response in time. Please respond quickly next time.", language)
        text_to_speech(translated, language, usage)
        return

    result = match_response(response, language)

    if result == "yes":
        reply = translate_text("Ok, do you need something else?", language)
        text_to_speech(reply, language, usage)
        handle_follow_up(language, usage)
    elif result == "no":
        reply = translate_text("Ok, tell me again!", language)
        text_to_speech(reply, language, usage)
        start_conversation(stop_flag, usage, monitor_thread)
    else:
        reply = translate_text("I didn't understand. Please answer Yes or No.", language)
        text_to_speech(reply, language, usage)
        return ask_user_satisfaction(language, usage)

#---------------------------------------------------------------------------------------------------------------------------
# Function to ask the user if they want to continue the conversation.
#---------------------------------------------------------------------------------------------------------------------------
def handle_follow_up(language, usage):
    from main.main import start_conversation, stop_flag, monitor_thread
    """Handle follow-up interactions."""
    follow_up_response = get_user_response_with_timeout(usage, timeout=30)
    usage["event"].append(f"Does the user want to continue the conversation?: {follow_up_response}")

    if follow_up_response is None or follow_up_response.strip() == "":
        print(f"User response (cleaned): {follow_up_response}")
        translated = translate_text("I didn't hear your response in time. Please respond quickly next time.", language)
        text_to_speech(translated, language, usage)
        usage["event"].append("Ending TTS: Timeout response")
        return

    result = match_response(follow_up_response, language)

    if result == "yes":
        reply = translate_text("Great! Tell me more.", language)
        text_to_speech(reply, language, usage)
        start_conversation(stop_flag, usage, monitor_thread)
    elif result == "no":
        reply = translate_text("Alright, have a great day!", language)
        text_to_speech(reply, language, usage)
        return
    else:
        reply = translate_text("I didn't understand. Please answer with Yes or No.", language)
        text_to_speech(reply, language, usage)
        return handle_follow_up(language, usage)