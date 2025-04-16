### User Requirements Specification Document

#### DIBRIS – Università di Genova, Scuola Politecnica, Software Engineering (80154)

**VERSION : 1.0**

**Authors**

- Soheil Samadian, student id number s5893603, email shl.smdn@gmail.com (University email s5893603@studenti.unige.it)
- Chiara Bertolotti, student id number s4993342, email bertolottichiara@libero.it (University email s4993342@studenti.unige.it)
- Lorenzo Mesi, student id number s5070110, email mesilorenzo@gmail.com (University email s5070110@studenti.unige.it)

**REVISION HISTORY**

| Version | Date | Authors | Notes |
| --- | --- | --- | --- |
| 1.0 | 6 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Based on an online meeting with the professor on April 30, 2024. |
| 1.1 | 27 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Revised according to the professor's notes on May 13, 2024. |
| 2.1 | 22 Feb 2025 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Document updates with the new goal of the project. |
| 2.2 | 11 Mar 2025 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Revised and updated the functional and non-functional requirements based on March 6th, 2025 meeting with Ericsson. |
| 2.3 | 16 Apr 2025 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Revised and updated both functional and non-functional requirements following the professor’s suggestions. |

## Table of Contents

1. [Introduction](#introduction)
  1. [Document Scope](#document-scope)
  2. [Definitions and Acronyms](#definitions-and-acronyms)
  3. [References](#references)
2. [System Description](#system-description)
  1. [Context and Motivation](#context-and-motivation)
  2. [Project Objectives](#project-objectives)
3. [Requirements](#requirements)
  1. [Stakeholders](#stakeholders)
  2. [Functional Requirements](#functional-requirements)
  3. [Non-Functional Requirements](#non-functional-requirements)

<a name="introduction"></a>

## 1. Introduction

<a name="document-scope"></a>

### 1.1 Document Scope

This document outlines the user requirements for the GoNear project, detailing the functionalities and constraints of the system.

<a name="definitions-and-acronyms"></a>

### 1.2 Definitions and Acronyms

| Acronym | Definition |
| --- | --- |
| 5G  | The Fifth-Generation Technology Standard for Cellular Networks |
| Jetson | NVIDIA Jetson (Embedded AI Computing Platform) |
| RIVA | RIVA is an SDK for building multimodal conversational systems, used for building and deploying AI applications that fuse vision, speech, sensors, and services together. |
| Nvidia Quadro P5000 | High-performance professional NVIDIA GPU based on the Pascal architecture. |
| JetPack | NVIDIA JetPack SDK accelerates AI application development. |
| Innovation Garage Lab | The New Technological Laboratories Baptized by Ericsson within the Three Research And Development Centers Of Genoa, Pisa And Pagani (Salerno) |
| IoT | Internet of Things |
| LLM | Large Language Model |
| API | Application Programming Interface |
| Docker | Containerization Platform |
| Python | High-level Programming Language |
| UI  | User Interface |
| STT | Speech To Text |
| TTS | Text To Speech |

<a name="references"></a>

### 1.3 References

[README](/docs/ref/README.md)

<a name="system-description"></a>

## 2. System Description

<a name="context-and-motivation"></a>

### 2.1 Context and Motivation

GoNear is an ongoing project initiated within the Innovation Garage Lab, focusing on developing a self-balanced robot, integrated with hardware components such as Arduino and Jetson, remotely controlled by a VR headset. Leveraging edge computing and 5G connectivity, the project aims to enhance the robot’s performance and resilience. 

This project is focused on making natural language interaction a key feature, which is crucial for expanding the robot’s potential applications. Built as a platform for research and experimentation, the robot enables continuous development and the exploration of new possibilities.

**GoNear Project Introduction:**

GoNear is an ongoing project initiated within the Innovation Garage Lab, focusing on developing a self-balanced robot remotely controlled by a VR headset. Leveraging edge computing and 5G connectivity, the project aims to enhance the robot's performance and resilience. The robot should be enable to receive questions from the user, process these questions using a remote Large Language Model (LLM) via an API call, and audibly respond to the user in real time.

<a name="project-objectives"></a>

### 2.2 Project Objectives

The final goal of this project is to enable the ability to **ask questions to the robot** and, after processing the question (prompt to a remote LLM) via an **API call**, **hear the response** from the robot.
One of the main goal is to analyze different STT and TTS models that are available and make some benchmarks to understand which one fits better, the correct model size and having an acceptable delay.  Possibly having these models running directly on the Jetson Orin.

The main requisites for the project are:

- **Real-time Response**: Achieve the lowest latency possible to enable seamless interaction.
- **Hardware Utilization**: Utilize the Jetson Orin Nano SDK 8 GB with JetPack 6.2 (based on Ubuntu 22.04).

The project can be divided into three main steps:

1. **Speech To Text (STT)**:
- Convert speech input to text to be used as a prompt for the LLM.
- **Preference**: If possible, run STT locally on the Jetson Orin. If not, call APIs to models running on a PC server with Nvidia Quadro P5000 (16 GB).
- **Alternative**: External API calls to LLMs like ChatGPT (if free of charge).
2. **Remote LLM Integration**:
- Call a remote API to process the collected prompt using an open-source LLM.
- **Possible Models**: Mistral 7B, Llama3 8B, up to 70B or other upcoming models with better performance.
3. **Text To Speech (TTS)**:
- Convert the textual response from the LLM to speech for audio output from the robot.
- **Preference**: Run TTS locally on the Jetson Orin if feasible, otherwise utilize the PC server.

Multi-Language Support:
- If possible, enable interaction in multiple languages, including **Italian** and **English**.

#### 2.2.1 Benchmarking and Model Analysis

One of the main goals is to **analyze different STT and TTS models** and perform benchmarks to identify:

- The best fitting models.
- The optimal model size.
- Acceptable latency and delay performance.

**Possible Solutions and References**:
- [Whisper on Jetson for Real-Time Speech-to-Text](https://wiki.seeedstudio.com/Edge/NVIDIA_Jetson/Application/Generative_AI/Whisper_on_Jetson_for_Real_Time_Speech_to_Text/)
- [Text-to-Speech Synthesis with F5 TTS](https://www.cytron.io/tutorial/nvidia-jetson-orin-nanotext-to-speech-synthesis-with-f5-tts?srsltid=AfmBOopnco3KXJP-Fg5Y-n3QnsoBD-mC4a2nOQBS3RYeiBLOfPle5rBt)
- [Speech AI on NVIDIA Jetson Tutorial](https://jetsonhacks.com/2023/08/07/speech-ai-on-nvidia-jetson-tutorial/)

<a name="requirements"></a>

## 3. Requirements

| Priority | Meaning |
| --- | --- |
| M   | **Mandatory** |
| D   | **Desirable** |
| O   | **Optional** |
| E   | **Future Enhancement** |

<a name="stakeholders"></a>

### 3.1 Stakeholders

The stakeholders involved in the GoNear project include:

- **Developers**: Responsible for the development, integration, and maintenance of the application.
- **Ericsson**: The primary designer and developer for the GoNear project, inviting additional developers to contribute towards its improvement while providing guidance and insights for project optimization to enhance its performance.
- **End Users**: Individuals utilizing the GoNear application for real-time communication purposes and interacting with the robot.

<a name="functional-requirements"></a>

### 3.2 Functional Requirements

| ID  | Description | Priority |
| --- | --- | --- |
| 3.2.1 | The system takes an audio file as input. | M |
| 3.2.2 | The system shall be able to convert the audio file into text locally. | M |
| 3.2.3 | The system shall be able to convert the audio file into text remotely. | M |
| 3.2.4 | The transcribed text should be passed to an LLM for further processing. | M |
| 3.2.5 | The LLM shall return a text response, which will then be converted into audio by the system. | M |
| 3.2.6 | The system shall be able to generate an audio output file from the LLM response using TTS, either locally or remotely. | M |
| 3.2.7 | The system shall guarantee conversation start/stop control (silence detection, max duration, voice commands). | M |
| 3.2.8 | The system responds to user queries within 5 seconds under normal conditions. | M |
| 3.2.9 | The system can select from a list of supported LLM models via CLI before starting a session. | D |
| 3.2.10 | The system includes a Yes/No prompt for conversation closure in chatbot interactions. | D |
| 3.2.11 | The system supports interaction in multiple languages (e.g., Italian). | D |

<a name="non-functional-requirements"></a>

### 3.3 Non-Functional Requirements

| ID  | Description | Priority |
| --- | --- | --- |
| 3.3.1 | The system provides CLI options to select input/output devices (microphone, speaker). | M |
| 3.3.2 | The system provides resource monitoring (CPU/GPU/RAM) with logging for analysis. | M |
| 3.3.3 | The implementation provides analysis and benchmarks of STT, LLM, and TTS models to identify the best performance and model size monitoring CPU, GPU and RAM resources. | M |
| 3.3.4 | The system should ensure compatibility with Jetson Orin Nano SDK 8 GB and JetPack 6.2. | M |
| 3.3.5 | The system may use RIVA (STT & TTS) once GPU resources are available. | O |
| 3.3.6 | The system includes an intuitive graphical user interface (GUI) for easy interaction and configuration. | E |
| 3.3.7 | The system should maintain an open-ended architecture for future integrations (e.g., emotion/gesture recognition). | E |
