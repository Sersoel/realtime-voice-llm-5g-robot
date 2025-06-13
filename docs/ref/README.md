In this directory are references for the document compilation. For example a list of questions and answers can be stored in this directory.
In this file for each resource a small description must be provided.

| Meeting's Date | Notes |
| --- | --- |
| 25 Febraury 2025 | Discussion about the architecture of the project. |
| 6 March 2025 | [Evaluation of STT, LLM and TTS development by Ericsson.](meetings-report.md#march_sixth)|
| 3 April 2025 | First project presentation to Ericsson. |
| 29 May 2025 | Final meeting: positive feedback from Ericsson. |

## QUESTIONS FOR ERICSSON:
1. What is the "context and motivation" of the project? (urs.ms section 2.1)

GoNear is an ongoing project initiated within the Innovation Garage Lab, focusing on developing a self-balanced robot, integrated with hardware components such as Arduino and Jetson, remotely controlled by a VR headset. Leveraging edge computing and 5G connectivity, the project aims to enhance the robot’s performance and resilience. 

This project is focused on making natural language interaction a key feature, which is crucial for expanding the robot’s potential applications. Built as a platform for research and experimentation, the robot enables continuous development and the exploration of new possibilities.

2. How do you want to use the display on the robot? (e.g user interface)

They'd like to use the display on the robot for user interface.

3. Can we have some photos and videos of the robot? Can we have a photo of the internal structure of the robot (we can also design the structure but we need the components)? ("drs.md" section 3)

They gave us the internal structure of the robot (.pptx file) and they're are going to share with us photos and videos about the robot.

4. Do we have assumptions or particular constraints (drs.md section 2.3)?

- The main requirement is to have a real-time response with the lowest latency possible.
- The system uses a Jetson Orin Nano SDK 8 GB with JetPack 6.2 (based on Ubuntu 22.04).
- If possible, Speech-to-Text (STT) and Text-to-Speech (TTS) should run locally on the Jetson Orin 8 GB. If local execution is not feasible, the system should call APIs toward models running on a PC server equipped with an Nvidia Quadro P5000 card (16 GB), alongside the open-source LLM.

---

## USEFUL LINKS FOR THE IMPLEMENTATION (GIVEN BY ERICSSON)
## 1. Whisper on Jetson for Real-Time Speech-to-Text  
🔗 [Whisper on Jetson for Real-Time Speech-to-Text](https://wiki.seeedstudio.com/Edge/NVIDIA_Jetson/Application/Generative_AI/Whisper_on_Jetson_for_Real_Time_Speech_to_Text/)  

#### What does it contain?  
- A guide on how to **install and run Whisper by OpenAI** on Jetson Orin Nano.  
- It explains how to **optimize Whisper** to achieve real-time speech recognition with **low latency**.  
- Demonstrates the use of **Faster-Whisper** (an optimized version) to run the model more efficiently on GPU.  

#### Why is it useful?  
- **Whisper** is one of the best **STT (Speech-to-Text)** models currently available.  
- This tutorial is **specific to Jetson** and helps **reduce resource consumption** while improving speed and performance.  

---

## 2. Text-to-Speech (TTS) on Jetson Orin Nano with F5-TTS  
🔗 [NVIDIA Jetson Orin Nano – Text-to-Speech Synthesis with F5-TTS](https://www.cytron.io/tutorial/nvidia-jetson-orin-nanotext-to-speech-synthesis-with-f5-tts?srsltid=AfmBOopnco3KXJP-Fg5Y-n3QnsoBD-mC4a2nOQBS3RYeiBLOfPle5rBt)  

#### What does it contain?  
- A tutorial on **F5-TTS**, a **Text-to-Speech** model optimized for Jetson Orin Nano.  
- It explains how to **install and configure** the model to generate real-time spoken audio.  
- Includes **code examples and configurations** to produce natural and fluid synthetic voices.  

#### Why is it useful?  
- It helps set up the **TTS** component directly on the Jetson.  
- **F5-TTS** is an alternative to **Coqui-TTS** and **NVIDIA Riva TTS**.  
- It can be a **lighter option** compared to other models, optimizing resource usage.  

---

## 3. Speech AI on Jetson – General Guide  
🔗 [Speech AI on NVIDIA Jetson – Tutorial](https://jetsonhacks.com/2023/08/07/speech-ai-on-nvidia-jetson-tutorial/)  

#### What does it contain?  
- A general introduction on how to implement **Speech AI** (STT and TTS) on Jetson devices.  
- It covers different solutions for:  
  - **Speech-to-Text (STT)**: Whisper, Vosk, DeepSpeech.  
  - **Text-to-Speech (TTS)**: Coqui-TTS, NVIDIA Riva.  
- Includes **tips on optimizing models for Jetson** using TensorRT.  

#### Why is it useful?  
- Provides a **comprehensive overview** of different solutions available for Speech AI on Jetson.  
- Helps in understanding **which model to choose** depending on latency and accuracy requirements.  