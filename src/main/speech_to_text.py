import speech_recognition as sr
import sounddevice as sd
import numpy as np
import time
import os
import webrtcvad
from scipy.io.wavfile import write
import langid
from scipy.signal import resample

def stt(usage, input_device_index, output_device_index=None):
    usage["event"].append("Starting STT")

    TARGET_SAMPLE_RATE = 16000
    FRAME_DURATION_MS = 30

    input_sample_rate = 48000
    frame_size = int(input_sample_rate * FRAME_DURATION_MS / 1000)

    if output_device_index is None:
        output_device_index = sd.default.device[1]
    output_info = sd.query_devices(output_device_index, 'output')
    output_sample_rate = int(output_info['default_samplerate'])

    vad = webrtcvad.Vad()
    vad.set_mode(1)

    FILENAME = "temp_recording.wav"

    def record_audio():
        print(f"\nStart speaking... (using input sample rate: {input_sample_rate} Hz)")
        recording = []
        silence_frames = 0
        max_silence_frames = 15
        timeout = 10
        start_time = time.time()
        active = False

        with sd.InputStream(device=input_device_index, samplerate=input_sample_rate,
                            channels=1, dtype='int16', blocksize=frame_size) as stream:
            while True:
                frame, _ = stream.read(frame_size)
                is_speech = vad.is_speech(frame.tobytes(), input_sample_rate)

                if is_speech:
                    if not active:
                        print("Speech detected, recording...")
                    active = True
                    silence_frames = 0
                    recording.append(frame)
                elif active:
                    silence_frames += 1
                    recording.append(frame)
                else:
                    recording.append(frame)

                if silence_frames >= max_silence_frames:
                    print("Silence detected, stopping recording.")
                    break
                if time.time() - start_time > timeout:
                    print("Timeout reached, stopping recording.")
                    break

        audio_np = np.concatenate(recording, axis=0)

        if input_sample_rate != TARGET_SAMPLE_RATE:
            number_of_samples = int(len(audio_np) * TARGET_SAMPLE_RATE / input_sample_rate)
            audio_resampled = resample(audio_np, number_of_samples).astype(np.int16)
        else:
            audio_resampled = audio_np

        write(FILENAME, TARGET_SAMPLE_RATE, audio_resampled)
        return FILENAME, audio_np

    audio_file, recorded_audio = record_audio()

    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)

    text = ""
    try:
        text = recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("No transcription available.")
    except sr.RequestError as e:
        print(f"Request error: {e}")

    detected_lang = None
    if text.strip():
        detected_lang, confidence = langid.classify(text)
        print(f"\nDetected language: {detected_lang} (Confidence: {confidence:.2f})")
        print(f"Preliminary transcription: {text}")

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

    try:
        print(f"Playing back recorded audio at native sample rate {input_sample_rate} Hz...")
        sd.play(recorded_audio, samplerate=input_sample_rate, device=output_device_index)
        sd.wait()
        print("Playback completed.")
    except Exception as e:
        print(f"Playback error: {e}")

    os.remove(audio_file)
    usage["event"].append(f"Ending STT. Request: {text}")

    return text, detected_lang