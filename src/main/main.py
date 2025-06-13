import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

from speech_to_text import stt
from text_to_speech import text_to_speech, ask_user_satisfaction
from llm.prompt import run_prompt
from pynvml import nvmlInit, nvmlDeviceGetHandleByIndex, nvmlDeviceGetMemoryInfo, nvmlShutdown, nvmlDeviceGetUtilizationRates, NVMLError

import time
import subprocess
import sounddevice as sd
from datetime import datetime
import threading
import psutil
import csv
import traceback

#---------------------------------------------------------------------------------------------------------------------------
# These two functions are used to guarantee that the program will be terminated correctly when the user presses CTRL+C 
# or CTRL+Z eliminating the residual files and stopping the threads.
#---------------------------------------------------------------------------------------------------------------------------
import signal

normal_exit = True  

def remove_audio_files(directory):
    # Controlla ed elimina file .mp3 e .wav nella directory indicata
    for filename in os.listdir(directory):
        if filename.endswith(".mp3") or filename.endswith(".wav"):
            file_path = os.path.join(directory, filename)
            try:
                os.remove(file_path)
                print(f"Deleted file: {file_path}")
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")

def cleanup_and_exit(signum=None, frame=None):
    global normal_exit
    print("\n[INFO] Cleaning up before exit...")

    if stop_flag and monitor_thread:
        stop_flag["stop"] = True 
        monitor_thread.join()

    # Usa il path assoluto della directory contenente questo file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    remove_audio_files(current_dir)

    if signum == signal.SIGINT:
        print("[INFO] Exiting due to CTRL+C")
        normal_exit = False
    elif signum == signal.SIGTSTP:
        print("[INFO] Exiting due to CTRL+Z")
        normal_exit = False
    else:
        print("[INFO] Normal exit")

    sys.exit(0)

signal.signal(signal.SIGINT, cleanup_and_exit)   # CTRL+C
signal.signal(signal.SIGTERM, cleanup_and_exit)  # kill
signal.signal(signal.SIGTSTP, cleanup_and_exit)  # CTRL+Z

#---------------------------------------------------------------------------------------------------------------------------
# This section is composed by functions used for real time resources monitoring.
#---------------------------------------------------------------------------------------------------------------------------
# A dictionary needed to define the parameters we want to monitor
stop_flag = None
usage = {"time": [], "cpu": [], "ram": [], "gpu": [], "event": []}
monitor_thread = None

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
import sounddevice as sd

def print_supported_sample_rates(device_index):
    supported_rates = [8000, 16000, 22050, 32000, 44100, 48000]
    print(f"\nTesting supported sample rates for device index {device_index}:")
    for rate in supported_rates:
        try:
            sd.check_input_settings(device=device_index, samplerate=rate)
            print(f"{rate} Hz supported")
        except Exception as e:
            print(f"{rate} Hz NOT supported: {e}")

def filter_virtual_devices(devices):
    virtual_keywords = ["pipewire", "default", "GNOME", "Firefox", "monitor", "loopback"]

    return [
        dev for dev in devices
        if not any(v.lower() in dev['name'].lower() for v in virtual_keywords)
    ]

def ask_device_preferences():
    global is_new_conversation

    devices = sd.query_devices()
    input_devices = [d for d in devices if d['max_input_channels'] > 0]
    output_devices = [d for d in devices if d['max_output_channels'] > 0]

    input_devices = filter_virtual_devices(input_devices)
    output_devices = filter_virtual_devices(output_devices)

    print("\nAvailable microphones:")
    for i, dev in enumerate(input_devices):
        print(f"{i}: {dev['name']} (max channels: {dev['max_input_channels']})")

    choice = int(input("\nSelect the input device (insert the number): "))
    if choice < 0 or choice >= len(input_devices):
        print("Invalid input device selection")
        exit()
    selected_input_index = devices.index(input_devices[choice])
    print(f"Microphone selected: {input_devices[choice]['name']} (index {selected_input_index})")
    print_supported_sample_rates(selected_input_index)

    print("\nAvailable output devices:")
    for i, dev in enumerate(output_devices):
        print(f"{i}: {dev['name']} (max channels: {dev['max_output_channels']})")

    choice = int(input("\nSelect the output device (insert the number): "))
    if choice < 0 or choice >= len(output_devices):
        print("Invalid output device selection")
        exit()
    selected_output_index = devices.index(output_devices[choice])
    print(f"Output device selected: {output_devices[choice]['name']} (index {selected_output_index})")

    return selected_input_index, selected_output_index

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
        return "question"
    
    clean_response = response_text.replace("*", "")
    print(f"Transcribed response: {clean_response}")
    text_to_speech(clean_response, language, usage)

    if clean_response.strip().endswith("?"):
        return "question"
    else:
        translated = translate_text("Are you satisfied with my answer? Please answer yes or no.", language)
        text_to_speech(translated, language, usage)
        return "feedback"

def start_conversation(stop_flag, usage, monitor_thread, input_device_index):

    while True:
        #  -----
        # | STT |
        #  -----
        transcipted_audio, language = stt(usage, input_device_index)

        #  -----
        # | LLM |
        #  -----
        usage["event"].append("Starting LLM")
        response = run_prompt(transcipted_audio, model="gem2", backend="gguf", threads=4)
        usage["event"].append(f"Ending LLM. Answer from LLM: {response}")
        # print(f"Data sec quest: {stop_flag}, {usage}, {monitor_thread}")

        #  -----
        # | TTS |
        #  -----
        usage["event"].append("Starting TTS FLOW")
        result = main_tts(response, language)  
        usage["event"].append(f"Ending TTS FLOW")

        if result == "question":
            # print("Detected question. Listening for follow-up answer...")
            continue 
        elif result == "feedback":
            ask_user_satisfaction(language, input_device_index, usage)
            break
        else:
            break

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

    normal_exit = True
    start = time.time()  # Set starting time
    
    try:
        # stop_flag, usage, monitor_thread = first_conversation()
        input_device_index, output_device_index = ask_device_preferences()
        stop_flag, usage, monitor_thread = monitor_resources(interval=0.1)
        # print(f"Data: {stop_flag}, {usage}, {monitor_thread}")
        
        #  -----
        # | STT |
        #  -----
        transcipted_audio, language = stt(usage, input_device_index)
        # print(f"Data after first STT: {stop_flag}, {usage}, {monitor_thread}")

        #  -----
        # | LLM |
        #  -----
        usage["event"].append("Starting LLM")
        response = run_prompt(transcipted_audio, model="gem2", backend="gguf", threads=4)
        usage["event"].append(f"Ending LLM. Answer from LLM: {response}")
        # print(f"Data after first LLM: {stop_flag}, {usage}, {monitor_thread}")

        #  -----
        # | TTS |
        #  -----
        usage["event"].append("Starting TTS FLOW")
        result = main_tts(response, language)
        usage["event"].append(f"Ending TTS FLOW")

        if result == "question":
            start_conversation(stop_flag, usage, monitor_thread, input_device_index)
        elif result == "feedback":
            ask_user_satisfaction(language, input_device_index, usage)

    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")
        traceback.print_exc()
        normal_exit = False
    
    finally:
        # Stop the thread for real-time resource monitoring
        if stop_flag and monitor_thread:
            stop_flag["stop"] = True 
            monitor_thread.join()

        current_dir = os.path.dirname(os.path.abspath(__file__))
        remove_audio_files(current_dir)

        if normal_exit:
            save_resource_data_to_csv(usage, append=True)

        end = time.time()
        length = end - start
        print(f"\nTime required for the conversation: {length:.2f} seconds")
        