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
| LLM | Large Language Model |
| API | Application Programming Interface |
| Arduino Programming | Programming Language for Arduino Boards |
| Docker | Containerization Platform |
| HTTP | Hypertext Transfer Protocol |
| Innovation Garage Lab | The New Technological Laboratories Baptized by Ericsson within the Three Research And Development Centers Of Genoa, Pisa And Pagani (Salerno) |
| IoT | Internet of Things |
| Jetson | NVIDIA Jetson (Embedded AI Computing Platform) |
| Python | High-level Programming Language |
| Serial Port | A Physical Communication Interface that Enables the Transfer of Data between Devices |
| TCP/IP | Transmission Control Protocol/Internet Protocol |
| UI  | User Interface |
| WebRTC | Web Real-Time Communication |
| YOLO | You Only Look Once (Object Detection Algorithm) |
| STT | Speech To Text |
| TTS | Text To Sppech |

<a name="references"></a>

### 1.3 References

[README](/docs/ref/README.md)

<a name="system-description"></a>

## 2. System Description

<a name="context-and-motivation"></a>

### 2.1 Context and Motivation

GoNear is an ongoing project initiated within the Innovation Garage Lab, focusing on developing a self-balanced robot, integrated with hardware components such as Arduino and Jetson, remotely controlled by a VR headset. Leveraging edge computing and 5G connectivity, the project aims to enhance the robot's performance and resilience. The motivation .................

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
- **Preference**: If possible, run STT locally on the Jetson Orin. If not, call APIs to models running on a PC server with Nvidia Quadro P6000 (24 GB).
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
| 3.2.1 | Implement **Speech to Text (STT)** conversion locally on Jetson Orin or remotely on a PC server with Nvidia Quadro P6000. | M   |
| 3.2.2 | Call **Remote LLM API** using the text prompt collected from STT. | M   |
| 3.2.3 | Implement **Text to Speech (TTS)** conversion locally on Jetson Orin or remotely on the PC server. | M   |
| 3.2.4 | Provide **Real-time Response** with the lowest latency possible. | M   |
| 3.2.5 | Support interaction in **multiple languages** (Italian and English). | D   |
| 3.2.6 | Analyze and **benchmark different STT and TTS models** to identify the best performance and model size. | M   |
| 3.2.7 | Integrate with the **5G router** for efficient data communication and low latency. | M   |
| 3.2.8 | Ensure **compatibility** with Jetson Orin Nano SDK 8 GB and JetPack 6.2. | M   |

<a name="non-functional-requirements"></a>

### 3.3 Non-Functional Requirements

| ID  | Description | Priority |
| --- | --- | --- |
| 3.3.1 | Design an intuitive graphical user interface (GUI) for easy interaction and configuration. | D   |
