import sys

sys.path.insert(1, '/home/lorenzo/Code/SE-PROJECT/se24-p23/src/SPEECH_TO_TEXT')
sys.path.insert(1, '/home/lorenzo/Code/SE-PROJECT/se24-p23/src/LLM_REQUEST')
sys.path.insert(1, '/home/lorenzo/Code/SE-PROJECT/se24-p23/src/TEXT_TO_SPEECH')

'''
from speech_to_text import stt
from openai_model import get_openai_response
from local_model import get_local_response
from text_to_speech import text_to_speech
'''

import time
import subprocess
import sounddevice as sd

def get_input_devices():
    """Execute 'pactl list sources' and returns the ALSA name of physical microphones"""
    try:
        result = subprocess.run(["pactl", "list", "sources"], capture_output=True, text=True, check=True)
        lines = result.stdout.splitlines()
        
        devices = []
        current_device = None

        for line in lines:
            line = line.strip()
            if line.startswith("Source #"):  # New device
                current_device = None  
            elif "alsa.name" in line:  # Find ALSA name
                current_device = line.split("=", 1)[1].strip().replace('"', '')  # Clean up
                devices.append(current_device)
        
        return devices
    except subprocess.CalledProcessError:
        print("System error: 'pactl list sources' failed.")
        return []

if __name__ == "__main__":
    # Main block: runs when the script is executed directly

    # Fetch API key from environment variables
    #OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # Find physical devices using PulseAudio
    alsa_devices = get_input_devices()
    if not alsa_devices:
        print("No physical microphones found")
        exit()

    # List of available microphones
    print("\nAvailable microphones:")
    for i, dev in enumerate(alsa_devices):
        print(f"{i}: {dev}")

    # Microphone selection
    choice = int(input("\nSeleziona il dispositivo (inserisci numero): "))
    selected_alsa_device = alsa_devices[choice]

    '''
    start = time.time()

    transcipted_audio, language = stt()
    #response = get_openai_response(transcipted_audio, OPENAI_API_KEY)
    response = get_local_response()
    text_to_speech(response, language)

    end = time.time()
    length = end - start
    print(f"\nTime required: {length:.2f} seconds")'
    '''