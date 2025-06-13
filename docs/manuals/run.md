## Setup & Execution Instructions

Follow the steps below to build and run the project using Docker.
These instructions are intended for **Linux systems** (e.g., Ubuntu, Fedora).

> ⚠️ Audio support is **not natively available** on macOS or WSL2 and may require additional configuration or workarounds.

### 1. Clone the Repository

```bash
git clone https://github.com/mnarizzano/se24-p23.git
cd se24-p23
```

### 2. System Requirements

Ensure the following are available on your system:

* **Docker** installed and running.
* **PulseAudio** running (enabled by default on most Linux distributions).

### 3. Build and Run the Project

#### Recommended: Use the provided script

You can use the `run.sh` helper script to automatically build and run the container.

1. Make it executable:

```bash
chmod +x run.sh
```

2. Run it:

```bash
./run.sh
```

### Alternative: Run Manually

First, build the Docker image:

```bash
docker build -t robot-interaction .
```

Then, run the container with audio and display support:

```bash
docker run -it --rm \
    --device /dev/snd \
    -v /tmp/.X11-unix:/tmp/.X11-unix \
    -e DISPLAY=$DISPLAY \
    -e PULSE_SERVER=unix:$XDG_RUNTIME_DIR/pulse/native \
    -v $XDG_RUNTIME_DIR/pulse:$XDG_RUNTIME_DIR/pulse \
    --group-add $(getent group audio | cut -d: -f3) \
    --net=host \
    robot-interaction
```
---

### Example: What to Expect When Running the App

When you run the application, you will go through a guided sequence of steps including microphone selection, recording, transcription, and audio playback. Here's a step-by-step example of a typical interaction:

#### 1. **Microphone Selection**

The system lists all available input devices and asks you to select one:

```
Available microphones:
0: HD-Audio Generic: ALC257 Analog (hw:1,0) (max channels: 2)
1: Family 17h/19h/1ah HD Audio Controller Stereo analogico (max channels: 4)

Select the input device (insert the number): 0
Microphone selected: HD-Audio Generic: ALC257 Analog (hw:1,0) (index 3)
```

#### 2. **Output Device Selection**

Now it prompts for the output device (e.g., speakers or HDMI output):

```
Available output devices:
0: HD-Audio Generic: HDMI 0 (hw:0,3) (max channels: 8)
1: HD-Audio Generic: HDMI 1 (hw:0,7) (max channels: 8)
2: HD-Audio Generic: HDMI 2 (hw:0,8) (max channels: 8)
3: hdmi (max channels: 8)
4: Family 17h/19h/1ah HD Audio Controller Stereo analogico (max channels: 2)

Select the output device (insert the number): 0
Output device selected: HD-Audio Generic: HDMI 0 (hw:0,3) (index 0)
```

#### 3. **Start the Interactive Conversation**

You’re now ready to speak. The system will listen when prompted and automatically stop recording when you finish speaking.
> **Action: Wait for “Start speaking...”, then speak clearly into the microphone. Stop talking when you’re done — the system will detect silence.**

```
Start speaking...
Speech detected, recording...
Silence detected, stopping recording.
```

#### 4. **Listen to the Transcription and AI Response**

After recording, the app will:

1. **Detect the language and transcribe your speech**.
2. **Generate an AI response** using a language model (LLM).
3. **Play the AI-generated response using TTS** (Text-to-Speech).

> **No action needed — just listen.**

```
Detected language: en
Transcription: hi where is the capital of Italy

AI Response: The capital of Italy is Rome.
Playing response...
Playback completed.
```

#### 5. **User Satisfaction Prompt**

The system will ask a follow-up question such as:
**"Are you satisfied with my answer? Please say 'yes' or 'no'."**

> **Action: Speak your response (e.g., “yes” or “no”) when prompted.**

Depending on your answer:

* Saying **“yes”** continues the conversation.
* Saying **“no”** prompts the system to let you **repeat your original question** and restart the response flow.

```
Start speaking...
Speech detected, recording...
Silence detected, stopping recording.

Transcription: yes
Playback completed.
```

#### 6. **Continue or End the Conversation**

Next, the system will ask:
**"Do you need anything else? Please say 'yes' or 'no'."**

> **Action: Respond clearly when prompted.**

Depending on your reply:

* Saying **“yes”** allows you to ask a new question, restarting the loop.
* Saying **“no”** will **end the session** and terminate the program gracefully.

```
Start speaking...
Speech detected, recording...
Silence detected, stopping recording.

Transcription: no I'm fine, thank you
Playback completed.
```

#### **Session Summary**

At the end, you’ll see how long the interaction took:

```
Total conversation time: 43.67 seconds
```