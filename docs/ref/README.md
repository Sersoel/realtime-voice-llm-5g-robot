<<<<<<< HEAD
In this directory are references for the document compilation. For example a list of questions and answers can be stored in this directory.
In this file for each resource a small description must be provided.

# Ericsson's Guidance and Key Insights for the Gonear Project: Meeting on April 8th, 2024

**Project Overview:**
The Gonear project involves the development of a web-based application utilizing WebRTC technology for real-time communication, with components including Arduino, Jetson, and a cloud backend.

**Key Objectives:**
- Containerize the application for efficient deployment and scalability.
- Provide a user-friendly solution with easy setup and navigation.
- Conduct a thorough analysis of the codebase to understand its functionalities and identify areas for improvement.
- Implement a protocol for network communication to handle scenarios such as connection loss and recovery.

**Technical Details:**
- The Gonear application utilizes WebRTC and web protocols, with backend components hosted in the cloud.
- Jetson serves as a key component, requiring containerization to manage services such as the camera and serial connections to Arduino.
- Control of the application is facilitated through scripts such as `kurento-bot.sh` and `theta-stream.sh`.
- Python is the primary language used for development on Jetson.
- The UI comprises a web socket with JavaScript and Angular, with Python for backend functionalities.
- YOLO version 4 is integrated for object detection.
- Challenges include managing heat issues with the commercial camera and ensuring robust communication between Arduino and Jetson.

**Development Roadmap:**
1. ***Code Analysis and Containerization:***
   - Thoroughly analyze the existing codebase to understand its functionalities.
   - Containerize the application components to facilitate deployment and scalability.

2. ***Protocol Implementation and Error Handling:***
   - Develop a protocol for network communication to handle scenarios like connection loss.
   - Implement mechanisms for graceful recovery, particularly for the serial interface between Arduino and Jetson (that is outdated).

3. ***Optimization and Enhancement:***
   - Explore optimization opportunities, such as between throttle and steering functionalities.
   - Investigate alternatives for serial communication within a Docker environment.
   - Enhance error handling mechanisms to ensure robust performance.

**Collaboration with Ericsson:**
- Collaboration with Ericsson involves sharing the Jetson setup, sequence documentation, and software.
- The initial focus will be on fulfilling Ericsson's requirements, followed by collaborative optimization efforts.

**Next Steps:**
- Collaboratively address the requirements outlined by Ericsson, focusing on efficient communication between Arduino, Jetson, and the cloud backend.
- Continuously iterate on the application, incorporating feedback and optimizing performance.

**Additional Notes:**
- Ericsson recommended a structured approach to understanding the project by navigating through specific folders in relative order: Jetson, Arduino, and Gonear-app.
- An important issue highlighted by Ericsson is the use of hardware with a Serial interface (between Arduino and Jetson) that is outdated.
- Ericsson advised against immediate code modifications, suggesting a focus on understanding the existing implementation initially.
- For the front-end, Ericsson utilizes a webUI, with a preference for the Chrome browser due to its support for WebRTC technology.

By following this roadmap and collaborating effectively with Ericsson, we aim to deliver a robust and scalable solution for the Gonear project.

=======
In this directory are references for the document compilation. For example a list of questions and answers can be stored in this directory.
In this file for each resource a small description must be provided.

## QUESTIONS FOR ERICSSON:
1. What is the "context and motivation" of the project? (urs.ms section 2.1)
2. How do you want to use the display on the robot? (e.g user interface)
3. Can we have some photos and videos of the robot? Can we have a photo of the internal structure of the robot (we can also design the structure but we need the components)? ("drs.md" section 3)
4. Do we have assumptions or particular constraints (drs.md section 2.3)?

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

---

These references provide valuable insights into **Speech-to-Text (STT)** and **Text-to-Speech (TTS)** solutions specifically tailored for **NVIDIA Jetson** devices. They are crucial for optimizing the GoNear project's real-time voice interaction system.
>>>>>>> master/main
