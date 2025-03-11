# **Meetings Report**

## <a name="march_sixth"></a> 6/3/2025
<details>
  <summary>Evaluation of Speech-to-Text (STT), LLM, and Text-to-Speech (TTS) Development</summary>

## **1. Meeting Details**
- **Date:** 6/3/25  
- **Time:** 14:00  
- **Location:** Online Meeting  
- **Attendees:**  
  - **Soheil**  
  - **Lorenzo**  
  - **Chiara**  
  - **Ericsson Representatives**  

## **2. Meeting Objectives**
The primary objectives of this meeting were to:

1. Determine how users can select input and output devices, including a monitor, microphone, and speakers.
2. Define an approach for selecting different LLM models dynamically.
3. Implement real-time resource monitoring for system efficiency tracking.
4. Establish a method for starting/stopping recording based on user-defined conditions and speech detection.
5. Plan the integration of RIVA (STT & TTS).
6. Discuss the long-term goal of chatbot interaction—allowing the AI to confirm the end of a conversation with a Yes/No prompt.



## **3. Discussion Points and Decisions**

### **3.1 Input/Output Device Selection (Lorenzo)**
  <summary>View details</summary>

- Users must be able to select their **input and output sources**.
  - **Input options:** Microphone, Input Text.
  - **Output options:** Speaker, **monitor (for displaying real-time conversation text)**.
- A command-line flag (`pactl list sources` for input and `pactl list sinks` for output) will list all available input/output devices.
- Users can specify devices via CLI arguments:
  ```bash
  --input mic1 --output speaker1
  ```
- The **monitor will be used to display real-time conversation text.**

**Action Items:**
- Develop **CLI support for selecting input/output devices**.
- Test **monitor integration for real-time text display**.


### **3.2 Model Selection (LLM) – Soheil**
  <summary>View details</summary>

- The system must support multiple models:
  - **Proprietary models:** OpenAI API.
  - **Open-source models:** LLaMA, Mistral.
- Model selection should be done via:
  - **Command-line flag**.
- **Performance benchmarking** is required to compare model efficiency and accuracy.

**Action Items:**
- List all **available models and API requirements**.
- Implement **CLI-based model selection**.
- Conduct **benchmark tests on speed, resource usage, and accuracy**.


### **3.3 Real-Time Resource Monitoring (Lorenzo, Chiara, Soheil)**
  <summary>View details</summary>

- The system should allow **real-time monitoring of CPU/GPU/RAM usage**.
- Resource usage should be stored in a **log file**.
- Benchmarking should help determine which models perform better under different loads.

**Action Items:**
- Implement a **system monitor function**.
- Save benchmarking logs for **performance analysis**.


### **3.4 Conversation Start/End Control (Lorenzo, Chiara)**
  <summary>View details</summary>

- Users should be able to set conversation limits:
  - **Maximum duration.**
  - **Automatic speech detection to stop recording when silence is detected.**
  - **Manual voice commands like: “stop” for STT and “Are you satisfied with my answer?” for TTS**.
- Define **threshold values for silence detection**.

**Action Items:**
- Define **threshold settings for silence detection**.
- Implement **automatic conversation stop after silence detection**.


### **3.5 RIVA Implementation (STT & TTS) – (Lorenzo, Chiara)**
  <summary>View details</summary>

- The **RIVA code is not yet available**, but implementation should begin once the GPU is available.
- Compare **RIVA’s accuracy, latency, and resource usage** with other solutions.
- Ensure **compatibility of RIVA with the existing STT/TTS pipeline**.

**Action Items:**
- Set up the **RIVA environment**.
- Document **missing dependencies and integration challenges**.
- Prepare **a comparison matrix for RIVA vs. other STT/TTS models**.


### **3.6 Chatbot Interaction for Conversation Closure (TTS – Chiara)**
  <summary>View details</summary>

- The chatbot should detect when a conversation is complete and ask: **"Do you need anything else?" (Yes/No)**.
- If the user responds **"No"**, the conversation should end.
- If the user responds **"Yes"**, the chatbot should continue the conversation.
- The system architecture should remain open-ended to support future integrations (Emotion Detection, Gesture Recognition, translation APIs).

**Action Items:**
- Define the **workflow for Yes/No conversation closure**.

</details>
