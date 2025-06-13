## GoNear - REAL-TIME VOICE INTERACTION WITH LLM FOR 5G ROBOT

## Design Requirement Specification Document

DIBRIS – Università di Genova, Scuola Politecnica, Software Engineering (80154)

<div align='left'> <b> Authors </b> <br> Chiara Bertolotti <br> Lorenzo Mesi <br> Soheil Samadian </div>

### REVISION HISTORY

| Version | Date | Authors | Notes |
| --- | --- | --- | --- |
| 1.0 | 6 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Based on an online meeting with the professor on April 30, 2024. |
| 1.1 | 27 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Revised according to the professor's notes on May 13, 2024. |
| 2.1 | 22 Feb 2025 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Document updates with the new goal of the project. |
| 2.2 | 14 Mar 2025 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | A near-final version of the drs was uploaded. |
| 2.3 | 12 June 2025 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Moved System Data into Structural Diagrams and added System Inputs and System Outputs content. |

## Table of Content

1. [Introduction](#intro)
  1. [Purpose and Scope](#purpose)
  2. [Definitions](#def)
  3. [Document Overview](#overview)
  4. [Bibliography](#biblio)
2. [Project Description](#description)
  1. [Project Introduction](#project-intro)
  2. [Technologies used](#tech)
  3. [Assumptions and Constraints](#constraints)
3. [System Overview](#system-overview)
  1. [System Architecture](#architecture)
  2. [System Interfaces](#interfaces)
  3. [System Data](#data)
    1. [System Inputs](#inputs)
    2. [System Outputs](#outputs)
4. [System Module 1](#sys-module-1)
  1. [Structural Diagrams](#sd)
     1. [Object Diagram](#od)
     2. [Dynamic Models](#dm)

## <a name="intro"></a> 1 Introduction

<details>
    <summary> The design specification document reflects the design and provides directions to the builders and coders of the product.</summary>
    <p></p>
    <p>Through this document, designers communicate the design for the product to which the builders or coders must comply. The design specification should state how the design will meet the requirements.</p>
</details>

### <a name="purpose"></a> 1.1 Purpose and Scope

<details> 
    <summary> The goal of this section is to describe the purpose of this document and intended audience.</summary>
    <p></p>
    <p>This document outlines the user requirements for the GoNear project, detailing the functionalities and constraints of the system. It serves as a guide for developers, stakeholders, and other involved parties to understand the goals, expectations, and technical specifications of the project. The intended audience includes the project team members, stakeholders from Ericsson, academic supervisors, and potential future contributors to the project.</p>
</details>

### <a name="def"></a> 1.2 Definitions

<details> 
    <summary> Provide definitions and acronyms used throughout the document to ensure a common understanding among all readers.</summary>
    <p></p>
    <p>This subsection defines key terms and acronyms used in this document.</p>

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

</details>

### <a name="overview"></a> 1.3 Document Overview

<details> 
    <summary> Explain how the document is organized.</summary>
    <p></p>
The document is organized as follows:
<p> </p>

1. **Introduction**:
  
  - **Purpose and Scope**: Describes the purpose of the document and the intended audience.
  - **Definitions**: Provides definitions and acronyms used throughout the document to ensure a common understanding among all readers.
  - **Document Overview**: Explains how the document is organized.
  - **Bibliography**: Lists all references used in the document.
2. **Project Description**:
  
  - **Project Introduction**: Describes at a high level what the project aims to achieve and a possible solution.
  - **Technologies Used**: Describes the overall architecture and the technologies used in the project.
  - **Assumptions and Constraints**: Outlines the assumptions and constraints that affect the design and implementation of the project.
3. **System Overview**:
  
  - **System Architecture**: Provides a detailed description of the system architecture, including the various components and their interactions.
  - **System Interfaces**: Describes the interfaces between different system components, including hardware and software interfaces.
  - **System Data**: Describes the data used in the system, including inputs, outputs, and data flow between components.
4. **System Module 1**:
  
  - **Structural Diagrams**: Includes structural diagrams for the first system module, illustrating the relationships between different components.
    - **Class Diagram**: Provides a class diagram for the first system module, showing the classes, attributes, methods, and relationships.
      - **Class Description**: Provides detailed descriptions of the classes shown in the class diagram.
    - **Object Diagram**: Provides an object diagram for the first system module, showing instances of the classes and their relationships.
    - **Dynamic Models**: Describes the dynamic behavior of the system through sequence diagrams, state diagrams, etc.
5. **System Module 2**:
  
  - Follows a similar structure to System Module 1, detailing the components, diagrams, and dynamic models specific to this module.

</details>

### <a name="biblio"></a> 1.4 Bibliography

<details> 
    <summary> List all references used in the document.</summary>
    <p></p>
    <p>This subsection lists the documents, web pages, and other sources of information referred to in this document.</p>
    <ul>
         <li><a href="./GoNear_architecture.pdf">GoNear presentation about robot's architecture</a></li>
    </ul>
</details>

## <a name="description"></a> 2 Project Description

### <a name="project-intro"></a> 2.1 Project Introduction

<details>  
    <summary> Describe at a high level what the project aims to achieve and a possible solution.</summary> 
    <p></p>
    <p>The project is divided into three main steps:</p>  
    <ol>  
        <li><strong>Speech to Text (STT):</strong> Convert spoken input into text, which is then used as a prompt for the LLM.</li>  
        <li><strong>Remote API Call:</strong> Send the collected text prompt to a remote LLM via an API call for processing.</li>  
        <li><strong>Text to Speech (TTS):</strong> Convert the LLM's textual response into speech to provide an audible reply from the robot.</li>  
    </ol>  
    <p>To make this process effective, we need to test different STT and TTS libraries and LLMs to find the most efficient, based on the architecture we have available:</p>  
    <ol>  
        <li>NVIDIA Jetson Orin Nano (8GB) with JetPack 6.2 (based on Ubuntu 22.04)</li>  
        <li>Nvidia Quadro P5000 (16GB)</li>    
    </ol>
    <p>The process of selecting the best LLM is crucial because the main requirement is to achieve a real-time response with the lowest possible latency.</p>
    <p>The solution will be delivered as a Docker file containing all the requirements and dependencies necessary to execute the python files. For each step a python file is creted
    to develop the STT, LLM request and TTS functionalities.</p>

</details>

### <a name="tech"></a> 2.2 Technologies Used

<details>  
    <summary>Describe the overall architecture and the technologies used.</summary>  
    <p></p>
    <p>The project is designed using a <strong>monolite structure</strong>, where the Speech-to-Text (STT), Language Model Processing (LLM), and Text-to-Speech (TTS) functionalities are called by the main python file. Everything is encapsulated within a single Docker container in which all the dependencies are installed, in order to facilitate the execution of the whole architecture.</p>  
    <p>Once each service is built and containerized, <strong>Docker Compose</strong> is used to orchestrate and interconnect the containers, allowing them to communicate seamlessly using REST APIs (via FastAPI) or gRPC for lower latency. This setup ensures a structured, scalable, and maintainable system that can be easily deployed across various environments, including:</p>  
    <ul>
        <li><strong>Hardware:</strong> NVIDIA Jetson Orin Nano, high-performance PC servers with GPUs (e.g., Nvidia Quadro P5000).</li>  
        <li><strong>Software:</strong> Local development environments, cloud-based servers, and edge computing platforms.</li>  
    </ul>
    <p>By <strong>isolating the project</strong> within a Docker container, the architecture ensures:</p>
    <ul>
        <li><strong>Isolated and reproducible environment:</strong> Docker creates an identical development environment between different team members, eliminating problems of compatibility between operating systems and dependencies.</li>  
        <li><strong>Portability:</strong> A Docker project can run on any machine that supports Docker, regardless of the underlying operating system.</li>  
        <li><strong>Security:</strong> The isolation of the container reduces the risk of conflicts with the host operating system or other installed software.</li>  
    </ul>
    <p><strong>The main technologies used are:</strong></p>
    <ol>  
        <li>Python – The primary programming language for implementing the STT, LLM, and TTS services.</li>
        <li>Docker & Docker Compose – For containerization and microservice orchestration.</li>    
        <li>gRPC (optional) – To enable low-latency communication where necessary.</li>  
    </ol>
    <p>This approach ensures <strong>efficient real-time processing</strong> of speech input while maintaining a highly modular and adaptable system architecture.</p>  
</details>

### <a name="constraints"></a> 2.3 Assumptions and Constraints

<details> 
    <summary> Describe the assumptions and constraints of the project.</summary>
    <p></p>
    <p>This section outlines the assumptions and constraints that affect the design and implementation of the GoNear project. These may include hardware limitations, network conditions, and other environmental factors.</p> 
        <li>The main requirement is to have a real-time response with the lowest latency possible.</li>
        <li>The system uses a Jetson Orin Nano SDK 8 GB with JetPack 6.2 (based on Ubuntu 22.04).</li>
        <li>If possible, Speech-to-Text (STT) and Text-to-Speech (TTS) should run locally on the Jetson Orin 8 GB. If local execution is not feasible, the system should call APIs toward models running on a PC server equipped with an Nvidia Quadro P5000 card (16 GB), alongside the open-source LLM.</li>
</details>

## <a name="system-overview"></a> 3 System Overview

<details> 
    <summary> Provide a summary of the system overview.</summary>
    <p></p>
    <p>The system in which the project runs is a Jetson Orin Nano SDK 8 GB with JetPack 6.2 (based on Ubuntu 22.04) located in the robot itself, which is also equiped with a MICROPHONE to capture the input voice and a SPEAKER to reproduce the response generated by the LLM.</p>
</details>

### <a name="architecture"></a> 3.1 System Architecture

<details> 
    <summary> Describe the system architecture in detail.</summary>
    <p></p>
    <p>The system architecture is described by the following image: </p>
    <img src="https://github.com/mnarizzano/se24-p23/blob/dev/docs/drs/imgs/Robot_Components.png" alt="System components">
</details>

### <a name="interfaces"></a> 3.2 System Interfaces

<details> 
    <summary> Describe the system interfaces.</summary>
    <p></p>
    <p>The system interface is described by the following image:</p>
    <img src="https://github.com/mnarizzano/se24-p23/blob/dev/docs/drs/imgs/System_Architecture.png" alt="System interface">
</details>

### <a name="data"></a> 3.3 System Data

<details> 
    <summary>Describe the data used in the system.</summary>
    <p></p>
    <p>As described in the previous sections, our system handles audio in MP3 and WAV formats, as well as textual data—all of which are visible to the user during the conversation. Once the conversation has ended, a CSV file becomes available, containing information about the resources used during the interaction and the quantity of each resource that was utilized.</p>
</details>

#### <a name="inputs"></a> 3.3.1 System Inputs

<details> 
    <summary>Describe the system inputs.</summary>
    <p></p>
    <p>The system takes as input the user's voice, which initiates the conversation, along with the user's preferred audio device. This preference is provided by entering a number corresponding to the available microphone and audio output devices to be used during the interaction.</p>
</details>

#### <a name="outputs"></a> 3.3.2 System Outputs

<details> 
    <summary>Describe the system outputs.</summary>
    <p></p>
    <p>The system output consists solely of an audio response generated as a reply to the user's input. This audio is played through the selected output device and represents the system's only direct feedback to the user.</p>
</details>

## <a name="sys-module-1"></a> 4 System Module 1

<details> 
    <summary> Provide a summary of System Module 1.</summary>
    <p></p>
    <p>This section describes the first system module, including its components, functionalities, and design.</p>
</details>

### <a name="sd"></a> 4.1 Structural Diagrams

<details> 
    <summary> Provide structural diagrams for System Module 1.</summary>
    <p></p>
    <p>This section includes visual representations of the project's architecture and components, illustrating the structure and interactions within the project.</p>
</details>

### <a name="od"></a> 4.1.1 Object Diagram

<details> 
    <summary> Describe the static structure and object relationships of the system during execution.</summary>
    <p></p>
    <p>The diagram in the next section illustrates the structural organization of the project in terms of Python modules. Even though the system is not implemented using object-oriented classes, it follows a modular structure that separates the main functionalities into distinct scripts.</p>

1. `main.py`: Coordinates the whole process.
2. `speech_to_text.py`: Handles the speech-to-text conversion.
3. `prompt.py`: Sends the prompt to the LLM and receives a response.
4. `text_to_speech.py`: Converts the LLM response into spoken output.

<p>The image below also shows how these modules are connected.</p>

</details>

### <a name="dm"></a> 4.2 Dynamic Models

<details> 
    <summary> Describe the dynamic behavior of the system.</summary>
    <p></p>
    <p>This section describes the dynamic behavior of the system using a flowchart diagram. The model illustrates how the system processes input and generates output through various stages.</p>

<p>The following diagram represents the real-time flow of a conversation between the user and the system:</p>

<ol>
    <li>The user selects the input and output audio devices.</li>
    <li>The system enters a loop where it:</li>
    <ul>
        <li>Waits for the user's speech input.</li>
        <li>Transcribes the input using STT.</li>
        <li>Sends the transcribed text to the LLM.</li>
        <li>Receives the LLM response.</li>
        <li>Converts the response into speech using TTS.</li>
        <li>Plays the response through the selected output device.</li>
    </ul>
    <li>After the response is delivered, the system asks the user whether to continue or end the conversation.</li>
</ol>

<p>This flow continues until the user chooses to terminate the session.</p>

<img src="https://github.com/mnarizzano/se24-p23/blob/dev/docs/drs/imgs/Flowchart.png" alt="Flowchart of System Behavior" width="600"/>

</details>