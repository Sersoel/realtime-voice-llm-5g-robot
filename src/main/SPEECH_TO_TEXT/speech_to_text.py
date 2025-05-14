import speech_recognition as sr
import sounddevice as sd
import numpy as np
import time
import os
import webrtcvad
from scipy.io.wavfile import write
import langid

def stt(usage):
    usage["event"].append("Starting STT")

    SAMPLE_RATE = 16000
    FRAME_DURATION_MS = 30
    FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION_MS / 1000)
    FILENAME = "temp_recording.wav"

    vad = webrtcvad.Vad()
    vad.set_mode(1)

    def record_audio():
        print("\nStart speaking... You have a few seconds.")
        recording = []
        silence_frames = 0
        max_silence_frames = 15
        timeout = 10
        start_time = time.time()
        active = False

        # Open input stream from microphone
        with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype='int16', blocksize=FRAME_SIZE) as stream:
            while True:
                frame, _ = stream.read(FRAME_SIZE)
                is_speech = vad.is_speech(frame.tobytes(), SAMPLE_RATE)

                if is_speech:
                    active = True
                    silence_frames = 0
                    recording.append(frame)
                elif active:
                    silence_frames += 1
                    recording.append(frame)
                else:
                    recording.append(frame)

                if silence_frames >= max_silence_frames:
                    print("Recording stopped (silence).")
                    break
                if time.time() - start_time > timeout:
                    print("Recording stopped (timeout).")
                    break

        # Concatenate all recorded frames into a single audio array
        audio_np = np.concatenate(recording, axis=0)
        write(FILENAME, SAMPLE_RATE, audio_np)
        return FILENAME

    audio_file = record_audio()

    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)

    # Initial transcription (without specifying language)
    text = ""
    try:
        text = recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("No transcription available.")
    except sr.RequestError as e:
        print(f"Request error: {e}")

    # Detect language using langid
    detected_lang = None
    if text.strip():
        detected_lang, confidence = langid.classify(text)
        print(f"\nDetected language: {detected_lang} (Confidence: {confidence:.2f})")
        print(f"Preliminary transcription: {text}")

    # If detected language is unreliable, try manual fallback
    if detected_lang not in ['it', 'en', 'fr', 'de', 'es']:
        print("Language not reliably recognized. Trying fallback languages.")
        candidate_languages = {
            "it": "it-IT",
            "en": "en-US",
            "fr": "fr-FR",
            "de": "de-DE",
            "es": "es-ES"
        }

        for lang_code, lang_tag in candidate_languages.items():
            try:
                text = recognizer.recognize_google(audio, language=lang_tag)
                if text.strip():
                    detected_lang = lang_code
                    print(f"\nDetected language (fallback): {lang_tag}")
                    print(f"Transcription: {text}")
                    break
            except sr.UnknownValueError:
                continue
            except sr.RequestError as e:
                print(f"Error with language {lang_tag}: {e}")
                break

    if not text:
        print("No valid transcription was obtained.")

    os.remove(audio_file)
    usage["event"].append(f"Ending STT. Request: {text}")

    return text, detected_lang