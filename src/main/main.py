from SPEECH_TO_TEXT.speech_to_text import stt
from LLM_REQUEST.local_model import get_local_response
from TEXT_TO_SPEECH.text_to_speech import text_to_speech
import time

if __name__ == "__main__":
    # Main block: runs when the script is executed directly

    # Fetch API key from environment variables
    #OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


    start = time.time()

    transcipted_audio, language = stt()
    #response = get_openai_response(transcipted_audio, OPENAI_API_KEY)
    response = get_local_response()
    text_to_speech(response, language)

    end = time.time()
    length = end - start
    print(f"\nTime required: {length:.2f} seconds")
