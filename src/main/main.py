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
import pulsectl
import sounddevice as sd

if __name__ == "__main__":
    # Main block: runs when the script is executed directly

    # Fetch API key from environment variables
    #OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


    def get_input_devices():
        with pulsectl.Pulse('python-pulse') as pulse:
            sources = pulse.source_list()
            input_sources = [s for s in sources if "monitor" not in s.name.lower()]
            for i, device in enumerate(input_sources):
                print(f"Device {i + 1}: {device.description}")

    get_input_devices()


    '''
    start = time.time()

    transcipted_audio, language = stt()
    #response = get_openai_response(transcipted_audio, OPENAI_API_KEY)
    response = get_local_response()
    text_to_speech(response, language)

    end = time.time()
    length = end - start
    print(f"\nTime required: {length:.2f} seconds")
    '''