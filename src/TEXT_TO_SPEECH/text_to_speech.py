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

# Add the main folder (src) to the Python search path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from SPEECH_TO_TEXT.speech_to_text import stt  # Import the stt function from the speech_to_text.py module

# Function that handles text-to-speech conversion
def text_to_speech(response, language):
    start = time.time()

    # Create the audio file using gTTS
    tts = gTTS(text=response, lang=language)
    output_audio = "/home/chiaberta/se24-p23/src/TEXT_TO_SPEECH/output.mp3"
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
    response = get_user_response_with_timeout(timeout=20)

    # If the response is None or empty, inform the user that they were too slow
    if not response or response.strip() == "":
        print(f"User response (cleaned): {response}")  # Debug
        text_to_speech("I didn't hear your response in time. Please respond quickly next time.", language)
        return

    # Clean the response
    response = response.strip().lower().translate(str.maketrans('', '', string.punctuation))

    if response == "yes":
        text_to_speech("Ok, do you need something else?", language)
        handle_follow_up(language)  # Called to handle the follow-up response

    elif response == "no":
        text_to_speech("Ok, tell me again!", language)
        handle_follow_up(language)  # Called to handle the follow-up response

    else:
        text_to_speech("I didn't understand. Yes or No?", language)
        return ask_user_satisfaction(language)  # Repeats the response check


def handle_follow_up(language):
    # Asks if the user wants to continue
    follow_up_response = get_user_response_with_timeout(timeout=20)

    # If the response is None or empty, inform the user
    if not follow_up_response or follow_up_response.strip() == "":
        print(f"User response (cleaned): {follow_up_response}")  # Debug
        text_to_speech("I didn't hear your response in time. Please respond quickly next time.", language)
        return

    follow_up_response = follow_up_response.strip().lower().translate(str.maketrans('', '', string.punctuation))

    if follow_up_response and follow_up_response == "yes":
        text_to_speech("Great! Tell me more.", language)
        return main(language)  # Ask for another response
    elif follow_up_response and follow_up_response == "no":
        text_to_speech("Alright, have a great day!", language)
        return  # End the program
    else:
        text_to_speech("I didn't understand. Please answer with Yes or No.", language)
        return handle_follow_up(language)  # Asks again for a valid response

def main(language):
    # Get the audio transcription from the stt() function as the initial response
    # print("Listening for the initial response from the user...")
    response_text = input("Simulated LLM response: ")

    if response_text is None or response_text.strip() == "":
        text_to_speech("I didn't catch that. Please try again.", language)
        return main(language)

    print(f"Transcribed response: {response_text}")
    text_to_speech(response_text, language)

    # If the transcribed response ends with "?", consider it a question and start again with teh flow (STT -> LLM -> TTS)
    if response_text.strip().endswith("?"):
        print("Detected question. Listening for follow-up answer...")
        return main(language)
    else:
        text_to_speech("Are you satisfied with my answer? Please answer yes or no.", language)
        ask_user_satisfaction(language)

if __name__ == "__main__":
    language = "en"  # We'll pass the correct language from STT
    main(language)