import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

from SPEECH_TO_TEXT.speech_to_text import stt
from TEXT_TO_SPEECH.text_to_speech import text_to_speech, ask_user_satisfaction
from llm.prompt import run_prompt
from pynvml import nvmlInit, nvmlDeviceGetHandleByIndex, nvmlDeviceGetMemoryInfo, nvmlShutdown, nvmlDeviceGetUtilizationRates, NVMLError

import time
import subprocess
import sounddevice as sd
from datetime import datetime
import threading
import psutil
import csv

#---------------------------------------------------------------------------------------------------------------------------
# These two functions are used to guarantee that the program will be terminated correctly when the user presses CTRL+C 
# or CTRL+Z eliminating the residual files and stopping the threads.
#---------------------------------------------------------------------------------------------------------------------------

import signal

def cleanup_and_exit(signum=None, frame=None):
    print("\n[INFO] Cleaning up before exit...")

    if stop_flag and monitor_thread:
        stop_flag["stop"] = True 
        monitor_thread.join()

    if os.path.exists(STATE_FILE):
        os.remove(STATE_FILE)

    remove_audio_files("main/TEXT_TO_SPEECH")
    remove_audio_files("main")
    
    if signum == signal.SIGINT:
        print("[INFO] Exiting due to CTRL+C")
    elif signum == signal.SIGTSTP:
        print("[INFO] Exiting due to CTRL+Z")
    else:
        print("[INFO] Normal exit")

    sys.exit(0)

signal.signal(signal.SIGINT, cleanup_and_exit)  # CTRL+C
signal.signal(signal.SIGTERM, cleanup_and_exit) # kill
signal.signal(signal.SIGTSTP, cleanup_and_exit) # CTRL+Z

def remove_audio_files(directory):
    # Check for .mp3 and .wav files and delete them
    for filename in os.listdir(directory):
        if filename.endswith(".mp3") or filename.endswith(".wav"):
            file_path = os.path.join(directory, filename)
            try:
                os.remove(file_path)
                print(f"Deleted file: {file_path}")
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")

#---------------------------------------------------------------------------------------------------------------------------
# We need to find a way to save the state of the boolean variable (is_new_conversation) to prevent asking the user to select 
# the input and output device again when the main function is called to continue the conversation.
#---------------------------------------------------------------------------------------------------------------------------

import pickle
STATE_FILE = "state.pkl"

def save_state(is_new):
    """Save the state in a file to keep the persistency between esecutions"""
    with open(STATE_FILE, "wb") as f:
        pickle.dump(is_new, f)

def load_state():
    """Load the state into the file, if exist"""
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "rb") as f:
            return pickle.load(f)
    return True  # If the file doesn't exist, I assume is the firt execution

# Load the state at start
is_new_conversation = load_state()
# Monitor globals
monitor_thread = None
stop_flag = None

def first_conversation():
    global is_new_conversation
    global stop_flag, usage, monitor_thread

    # print(f"is_new_conversation out: {is_new_conversation}")

    if is_new_conversation:
        is_new_conversation = False
        save_state(is_new_conversation)
        # print(f"is_new_conversation in: {is_new_conversation}")
        ask_device_preferences()
        stop_flag, usage, monitor_thread = monitor_resources(interval=0.1)
        # print(f"Data: {stop_flag}, {usage}, {monitor_thread}")
    else:
        if not usage or any(key not in usage for key in ['time', 'cpu', 'ram', 'gpu', 'event']):
            print("Error: usage is incomplete or missing required keys!")
        else:
           print("Monitor already running, using existing references.")
    return stop_flag, usage, monitor_thread

#---------------------------------------------------------------------------------------------------------------------------
# This section is composed by functions used for real time resources monitoring.
#---------------------------------------------------------------------------------------------------------------------------
# A dictionary needed to define the parameters we want to monitor
usage = {"time": [], "cpu": [], "ram": [], "gpu": [], "event": []}

# A function used for the CSV file to determine whether to include the GPU resources column based on its availability on the PC
def check_gpu():
    try:
        nvmlInit()
        nvmlShutdown()
        return True
    except NVMLError:
        return False

def monitor_resources(interval=0.1):
    process = psutil.Process()
    stop_flag = {"stop": False}
    gpu_available = check_gpu()

    def collect():
        if gpu_available:
            nvmlInit()
        try:
            while not stop_flag["stop"]:
                current_time = datetime.now().strftime("%H:%M:%S")
                usage["time"].append(current_time)
                usage["cpu"].append(psutil.cpu_percent(interval=None))
                usage["ram"].append(psutil.virtual_memory().used / 1024 / 1024)

                if gpu_available:
                    handle = nvmlDeviceGetHandleByIndex(0)
                    usage["gpu"].append(nvmlDeviceGetUtilizationRates(handle).gpu)
                else:
                    usage["gpu"].append("N/A")

                usage["event"].append("Monitoring")

                # save_resource_data_to_csv(usage, append=True)

                time.sleep(interval)
        finally:
            if gpu_available:
                nvmlShutdown()

    monitor_thread = threading.Thread(target=collect)
    monitor_thread.start()
    return stop_flag, usage, monitor_thread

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
# This section is composed by seven functions for the input and output device selection.
#---------------------------------------------------------------------------------------------------------------------------
def ask_device_preferences():
    global is_new_conversation
    # Find physical devices using PulseAudio
    input_devices = get_input_devices()
    if not input_devices:
        print("No physical microphones found")
        exit()

    # List of available microphones
    print("\nAvailable microphones:")
    for i, dev in enumerate(input_devices):
        print(f"{i}: {dev}")

    # Microphone selection
    choice = int(input("\nSelect the input device (insert the number): "))
    selected_alsa_device = input_devices[choice]

    input_device_selected = input_device_selection(selected_alsa_device)
    if input_device_selected is None:
        print("Impossible to find the selected device")
        exit()


    # Find physical output devices using PulseAudio
    output_devices = get_output_devices()
    if not output_devices:
        print("No physical output devices found")
        exit()
    
    # List of available output devices
    print("\nAvailable output devices:")
    for i, dev in enumerate(output_devices):
        print(f"{i}: {dev}")

    # Output device selection
    choice = int(input("\nSelect the output device (insert the number): "))
    selected_output_device = output_devices[choice]

    output_device_selected = output_device_selection(selected_output_device)
    if output_device_selected is None:
        print("Impossible to find the selected output device")
        exit()

    return input_device_selected, output_device_selected

import platform

def extract_language_code(language):
    """Extracts only the language code, ignoring the region suffix (if present)."""
    return language.split('_')[0]

def get_system_language():
    """Get the operating system's language and remove the region suffix."""
    try:
        if platform.system() == "Linux":
            result = subprocess.run(["locale"], capture_output=True, text=True, check=True)
            for line in result.stdout.splitlines():
                if line.startswith("LANG="):
                    language = line.split("=")[1].split(".")[0]
                    return extract_language_code(language)  # Removes the region suffix
        elif platform.system() == "Darwin":  # macOS
            result = subprocess.run(["defaults", "read", "NSGlobalDomain", "AppleLanguages"], capture_output=True, text=True, check=True)
            language = result.stdout.splitlines()[0].strip().strip('"')
            return extract_language_code(language)  # Removes the region suffix
        else:
            print("Unsupported operating system.")
            return None
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Command failed: {e}")
        return None

def get_input_devices():
    """Executes 'pactl list sources' and returns the input audio devices."""
    try:
        system = platform.system()
        language = get_system_language()  # Detect the system language
        devices = []

        # Keywords to translate
        keywords = ["Source #", "Name:", "alsa.card_name"]

        # Translate the keywords into the system's language
        translated_keywords = [translate_text(keyword, language) for keyword in keywords]

        if system == "Linux":
            result = subprocess.run(
                ["pactl", "list", "sources"],
                capture_output=True, text=True, check=True
            )
            lines = result.stdout.splitlines()

            current_device = None
            is_input_device = False

            for line in lines:
                line = line.strip()
                if line.startswith(translated_keywords[0]):  # "Source #" or translated
                    current_device = None
                    is_input_device = False
                elif line.startswith(translated_keywords[1]) and "input" in line:
                    is_input_device = True
                elif translated_keywords[2] in line and is_input_device:
                    current_device = line.split("=", 1)[1].strip().replace('"', '')
                    devices.append(current_device)

        elif system == "Darwin":  # macOS
            result = subprocess.run(
                ["SwitchAudioSource", "-a", "-t", "input"],
                capture_output=True, text=True, check=True
            )
            devices = result.stdout.strip().split("\n")

        else:
            print(f"Operating system '{system}' not supported.")
            return []

        return devices

    except subprocess.CalledProcessError:
        print("System error: command execution failed.")
        return []

def get_output_devices():
    """Returns a list of output audio devices depending on the operating system."""
    try:
        system = platform.system()
        language = get_system_language()  # Detect the system language
        devices = []

        # Keywords to translate
        keywords = ["Sink #", "Name:", "alsa.card_name"]

        # Translate the keywords into the system's language
        translated_keywords = [translate_text(keyword, language) for keyword in keywords]

        if system == "Linux":
            result = subprocess.run(
                ["pactl", "list", "sinks"],
                capture_output=True, text=True, check=True
            )
            lines = result.stdout.splitlines()

            current_device = None
            is_output_device = False

            for line in lines:
                line = line.strip()
                if line.startswith(translated_keywords[0]):  # "Sink #" or translated
                    current_device = None
                    is_output_device = False
                elif line.startswith(translated_keywords[1]) and "output" in line:
                    is_output_device = True
                elif translated_keywords[2] in line and is_output_device:
                    current_device = line.split("=", 1)[1].strip().replace('"', '')
                    devices.append(current_device)

        elif system == "Darwin":  # macOS
            result = subprocess.run(
                ["SwitchAudioSource", "-a", "-t", "output"],
                capture_output=True, text=True, check=True
            )
            devices = result.stdout.strip().split("\n")

        else:
            print(f"Operating system '{system}' not supported.")
            return []

        return devices

    except subprocess.CalledProcessError:
        print("System error: command execution failed.")
        return []
    
def input_device_selection(alsa_name):
    """Find the index of the ALSA device in sounddevice"""
    devices = sd.query_devices()
    for i, device in enumerate(devices):
        if alsa_name in device['name']:
            print(f"Microphone selected: {device['name']} (index {i})")
            return device['name']
    print(f"No devices called '{alsa_name}'.")
    return None

def output_device_selection(alsa_name):
    """Find the index of the ALSA device in sounddevice for output devices."""
    devices = sd.query_devices()
    for i, device in enumerate(devices):
        if device['max_output_channels'] > 0 and alsa_name in device['name']:
            print(f"Output device selected: {device['name']} (index {i})")
            return device['name']
    print(f"No output devices called '{alsa_name}'.")
    return None

#---------------------------------------------------------------------------------------------------------------------------
# This function is used for the TTS call.
#---------------------------------------------------------------------------------------------------------------------------
def main_tts(response_text, language):

    if response_text is None or response_text.strip() == "":
        translated = translate_text("I didn't catch that. Please try again.", language)
        text_to_speech(translated, language, usage)
        return subprocess.run(["python3", "-m", "main.main"])

    print(f"Transcribed response: {response_text}")
    text_to_speech(response_text, language, usage)

    # If the transcribed response ends with "?", consider it a question and start again with teh flow (STT -> LLM -> TTS)
    if response_text.strip().endswith("?"):
        print("Detected question. Listening for follow-up answer...")
        return subprocess.run(["python3", "-m", "main.main"])
    else:
        translated = translate_text("Are you satisfied with my answer? Please answer yes or no.", language)
        text_to_speech(translated, language, usage)
        ask_user_satisfaction(language, usage)

#---------------------------------------------------------------------------------------------------------------------------
# This function is used to save the CSV file.
#---------------------------------------------------------------------------------------------------------------------------
csv_file_path = None

def save_resource_data_to_csv(resource_data, append=False):
    global csv_file_path
    
    if csv_file_path is None:
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        csv_file_path = os.path.join(os.path.dirname(__file__), f"resource_usage_data_{current_time}.csv")
    
    mode = 'a' if append else 'w'

    # Write the data in the CSV
    with open(csv_file_path, mode=mode, newline='') as file:
        writer = csv.writer(file)

        if not append:
            if check_gpu():
                writer.writerow(["Time (seconds)", "CPU Usage (%)", "RAM Usage (MB)", "GPU Usage (%)", "Event"])
            else:
                writer.writerow(["Time (seconds)", "CPU Usage (%)", "RAM Usage (MB)", "Event"])

        for i in range(len(resource_data["time"])):
            row = [resource_data["time"][i], 
                   resource_data["cpu"][i], 
                   resource_data["ram"][i]]
            
            # Add GPU if available
            if check_gpu():
                row.append(resource_data["gpu"][i])
            row.append(resource_data["event"][i])
            
            writer.writerow(row)

#---------------------------------------------------------------------------------------------------------------------------
#                                                               MAIN
#---------------------------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    try:
        stop_flag, usage, monitor_thread = first_conversation()

        #sd.default.device = (input_device_selected, output_device_selected)
    
        start = time.time() # Set starting time
        
        #  -----
        # | STT |
        #  -----
        transcipted_audio, language = stt(usage)
        # print(f"{usage}")

        #  -----
        # | LLM |
        #  -----
        usage["event"].append("Starting LLM")
        response = run_prompt(transcipted_audio, model="OpenAI", backend="gguf", threads=4)
        usage["event"].append(f"Ending LLM. Answer from LLM: {response}")

        #  -----
        # | TTS |
        #  -----
        usage["event"].append("Starting TTS FLOW")
        main_tts(response, language)
        usage["event"].append(f"Ending TTS FLOW")
    
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")
    
    finally:

        # Stop the thread for real-time resource monitoring
        if stop_flag and monitor_thread:
            stop_flag["stop"] = True 
            monitor_thread.join() 

        # save_resource_data_to_csv(usage, append=True)
        
        # If the conversation ends, remove the file storing the state of is_new_conversation to ensure a fresh start for the next call.
        if os.path.exists(STATE_FILE):
            os.remove(STATE_FILE)

        # Remove .mp3 and .wav files from the SPEECH_TO_TEXT and TEXT_TO_SPEECH directories
        remove_audio_files("main/TEXT_TO_SPEECH")
        remove_audio_files("main")
        
        # Set ending time
        end = time.time()
        length = end - start

        print(f"\nTime required for the conversation: {length:.2f} seconds")