import whisper
import time
import warnings
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import openai
import os
import torch
from TTS.api import TTS
from scipy.io import wavfile
import contextlib
import sys




# TODO 1: fix the audio is too short






def stt():
    # Recording setup
    SAMPLE_RATE = 18000  # Sample rate required by Whisper
    DURATION = 5         # Recoridng duration in seconds

    # Whisper model loading
    model = whisper.load_model("tiny")

    # Ignore warnings
    warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

    def record_audio(duration, sample_rate):
        FILENAME = "temp_recording.wav" # Temporary audio file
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
    # print("\nAudio transcription: " + result["text"])
    # print(f"\nTime required: {length:.2f} secondi")

    # Remove the temporary audio file
    os.remove(audio_file)

    return result["text"], result["language"]

def get_openai_response(prompt_text, key, model="gpt-3.5-turbo"):
    """
    Sends a prompt string to OpenAI's API and returns the generated response as a string.

    Parameters:
    - prompt_text (str): The user's input text to send to the API.
    - model (str): The language model to use (default is 'gpt-3.5-turbo').

    Returns:
    - str: The response from the OpenAI API, or an error message if something goes wrong.
    """


    try:
        # Create an OpenAI client instance (required in openai>=1.0.0)
        client = openai.OpenAI(api_key=key)

        # Use the chat completions endpoint to get a response from the model
        response = client.chat.completions.create(
            model=model,  # Specify the model to use
            messages=[     # The conversation history for context (system + user messages)
                {"role": "system", "content": "You are a helpful assistant."},  # System prompt for model behavior
                {"role": "user", "content": prompt_text}                        # User's input message
            ]
        )

        # Return the text content of the first response choice (trimmed of extra whitespace)
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"An error occurred (OpenAI): {str(e)}"


def text_to_speech(input_text, language):
    """
    Converts a text string to speech using the Google Text-to-Speech API.

    Parameters:
    - text (str): The text to convert to speech.

    Returns:
    - bytes: The binary audio data of the generated speech.
    """



    # Create a sample of a string(str class)
    # sample_phrase = "The capital of Italy is Rome."

    # Get device
    device = "cuda" if torch.cuda.is_available() else "cpu"

    # Define the model
    model = "tts_models/multilingual/multi-dataset/your_tts"

    # start = time.time()

    # Init TTS
    # tts = TTS(model).to(device)

    with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
        tts = TTS(model).to(device)

    output_audio = "/Users/soel/projects/uni/SE/SE_ProjectUniGeEricsson/src/tests/samples/output.wav"

    # Run TTS
    # Speaker_wav parameter is used to choose a voice with which reproduce the output audio
    #wav = tts.tts(text=sample_phrase, speaker_wav="/home/lorenzo/Code/SE_ProjectUniGeEricsson/src/tests/samples/Record3.mp3", language="en")
    # Text to speech to a file
    # tts.tts_to_file(text=input_text, language=language, speaker=tts.speakers[1], file_path=output_audio)

    with open(os.devnull, 'w') as fnull, contextlib.redirect_stdout(fnull), contextlib.redirect_stderr(fnull):
        tts.tts_to_file(text=input_text, language=language, speaker=tts.speakers[1], file_path=output_audio)

    # Ripristina sys.stderr dopo la conversione
    sys.stderr = sys.__stderr__

    # Play the audio
    # Legge il file audio appena generato
    sample_rate, audio_data = wavfile.read(output_audio)

    # Se l'audio è stereo, convertilo in mono
    if len(audio_data.shape) > 1:
        audio_data = np.mean(audio_data, axis=1)

    # Riproduce l'audio
    print("\nPlaying the response...")
    sd.play(audio_data, samplerate=sample_rate)

    # end = time.time()
    # length = end - start

    sd.wait()  # Attende la fine della riproduzione
    # Remove the file audio
    os.remove(output_audio)
    # print("Riproduzione completata.")

    # print(f"\nTempo impiegato: {length:.2f} secondi")


if __name__ == "__main__":
    # Main block: runs when the script is executed directly

    # Fetch API key from environment variables
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


    start = time.time()

    transcipted_audio, language = stt()
    response = get_openai_response(transcipted_audio, OPENAI_API_KEY)
    text_to_speech(response, language)

    end = time.time()
    length = end - start
    print(f"\nTime required: {length:.2f} seconds")
