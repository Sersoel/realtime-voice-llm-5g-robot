<<<<<<< HEAD
## GoNear - EDGE COMPUTING FOR 5G REMOTELY CONTROLLED ROBOT

## Design Requirement Specification Document

DIBRIS – Università di Genova. Scuola Politecnica, Corso di Ingegneria del Software 80154

<div align='right'> <b> Authors </b> <br> Chiara Bertolotti <br> Lorenzo Mesi <br> Soheil Samadian </div>

### REVISION HISTORY

| Version | Data | Author(s) | Notes |
| --- | --- | --- | --- |
| 1   | 17 July 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | First Version of the document: input of initial informations. |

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
        1. [Class Diagram](#cd)
            1. [Class Description](#cd-description)
        2. [Object Diagram](#od)
        3. [Dynamic Models](#dm)
5. [System Module 2](#sys-module-2)
   1. ...

## <a name="intro"></a> 1 Introduction

<details>
    <summary> The design specification document reflects the design and provides directions to the builders and coders of the product.</summary> 
    <p>Through this document, designers communicate the design for the product to which the builders or coders must comply. The design specification should state how the design will meet the requirements.</p>
</details>

### <a name="purpose"></a> 1.1 Purpose and Scope

<details> 
    <summary> The goal of this section is to describe the purpose of this document and intended audience.</summary>
    <p>This document outlines the user requirements for the GoNear project, detailing the functionalities and constraints of the system. It serves as a guide for developers, stakeholders, and other involved parties to understand the goals, expectations, and technical specifications of the project. The intended audience includes the project team members, stakeholders from Ericsson, academic supervisors, and potential future contributors to the project.</p>
</details>

### <a name="def"></a> 1.2 Definitions

<details> 
    <summary> Provide definitions and acronyms used throughout the document to ensure a common understanding among all readers.</summary>
    <p>This subsection defines key terms and acronyms used in this document.</p>

| Acronym | Definition |
| --- | --- |
| 5G  | The Fifth-Generation Technology Standard for Cellular Networks |
| API | Application Programming Interface |
| Arduino Programming | Programming Language for Arduino Boards |
| CradlePoint | Networking Solution Provider |
| Docker | Containerization Platform |
| Gradle | Build Automation Tool |
| GStreamer | Open-source Multimedia Framework |
| HTTP | Hypertext Transfer Protocol |
| Innovation Garage Lab | The New Technological Laboratories Baptized by Ericsson within the Three Research And Development Centers Of Genoa, Pisa And Pagani (Salerno) |
| IoT | Internet of Things |
| Jetson | NVIDIA Jetson (Embedded AI Computing Platform) |
| JSON | JavaScript Object Notation |
| Python | High-level Programming Language |
| Router | A Computer and Networking Device that Forwards Data Packets Between Computer Networks, Including Internetworks such as the Global Internet |
| Serial Port | A Physical Communication Interface that Enables the Transfer of Data between Devices |
| TCP/IP | Transmission Control Protocol/Internet Protocol |
| UI  | User Interface |
| WebRTC | Web Real-Time Communication |
| YOLO | You Only Look Once (Object Detection Algorithm) |

</details>

### <a name="overview"></a> 1.3 Document Overview

<details> 
    <summary> Explain how the document is organized.</summary>

The document is organized as follows:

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
    <p>This subsection lists the documents, web pages, and other sources of information referred to in this document.</p>
    <ul>
         <li>https://github.com/mcgarof/gonear-bot</li>
        <li>https://doc-kurento.readthedocs.io/en/latest/user/intro.html</li>
        <li>https://github.com/nickel110/libuvc</li>
        <li>https://github.com/nickel110/gstthetauvc</li>
    </ul>
</details>

## <a name="description"></a> 2 Project Description

### <a name="project-intro"></a> 2.1 Project Introduction

<details> 
    <summary> Describe at a high level what the project aims to achieve and a possible solution.</summary>
    <p>The GoNear project explores the opportunity to run some of the robot system functions on a microservice located on a router manufactured by Cradlepoint. The study aims to investigate possible improvements in terms of system responsiveness. The context of this project is the Innovation Garage Lab, where cutting-edge technologies such as edge computing and 5G connectivity are leveraged to enhance the performance and resilience of robotic systems.</p>
</details>

### <a name="tech"></a> 2.2 Technologies Used

<details> 
    <summary> Describe the overall architecture and the technologies used.</summary>
    <p>This section provides a description of the technologies used in the GoNear project, including WebRTC, Docker, Python, GStreamer, and various network protocols. We also utilize Jetson and the Theta Camera for advanced robotics integration and real-time video capture, enhancing the capabilities of our system.</p>
</details>

### <a name="constraints"></a> 2.3 Assumptions and Constraints

<details> 
    <summary> Describe the assumptions and constraints of the project.</summary>
    <p>This section outlines the assumptions and constraints that affect the design and implementation of the GoNear project. These may include hardware limitations, network conditions, and other environmental factors.</p>
</details>

## <a name="system-overview"></a> 3 System Overview

<details> 
    <summary> Provide a summary of the system overview.</summary>
    <p>This section gives a high-level overview of the GoNear system, including its architecture, interfaces, and data management.</p>
</details>

### <a name="architecture"></a> 3.1 System Architecture

<details> 
    <summary> Describe the system architecture in detail.</summary>
    <p>This subsection provides a detailed description of the system architecture, including the various components and their interactions.</p>
    
<p align="center">
  <img src="imgs/GraficoAzzurroGoNear.png" alt="System Architecture" width="80%">
</p>

### Main Components:

1. **User Interface**: The interaction point for the end user, used to send commands and receive feedback from the system.
  
2. **Cradlepoint Router**: Acts as an access point for communication between the user interface and the edge computing microservices. Uses protocols such as HTTP and WebRTC for this communication.
  
3. **Microservices**: Perform data processing and control algorithms. These services are offloaded to improve system responsiveness and are located on the Cradlepoint router.
  
4. **Robot Control System**: Receives sensor data from the robot and sends movement commands. Responsible for processing data from the robot and sending appropriate commands.
  
5. **Robot**: The physical device that executes movement commands and captures images or other sensor data. Communicates with the robot control system to send data and receive commands.
  
6. **Streaming Server**: Manages the video feed captured by the robot and streams it to the user interface, allowing the user to see what the robot sees in real-time.
  

### Communication Flows:

- **From User Interface to Cradlepoint Router**:
  
  - It indicates communication from the user interface to the Cradlepoint router using HTTP or WebRTC.
- **From Cradlepoint Router to Microservices**:
  
  - It indicates that microservices on the router process data received from the user interface.
- **From Microservices to Robot Control System**:
  
  - It connects the microservices to the robot control system, indicating that processed commands are sent to the control system.
- **From Robot Control System to Robot**:
  
  - It shows communication from the control system to the robot, which receives movement commands.
- **From Robot to Robot Control System**:
  
  - It in the opposite direction shows the flow of sensor data from the robot to the control system.
- **From Robot to Streaming Server**:
  
  - It indicates that video captured by the robot is sent to the streaming server.
- **From Streaming Server to Cradlepoint Router and User Interface**:
  
  - They show the video stream flow from the streaming server to the router and then to the user interface, completing the visual feedback loop.

</details>

### <a name="interfaces"></a> 3.2 System Interfaces

<details> 
    <summary> Describe the system interfaces.</summary>
    <p>This subsection details the interfaces between different system components, including hardware and software interfaces.</p>
    <p><strong>Kurento</strong> is an open-source framework designed for building interactive multimedia applications using WebRTC technology. It serves as a robust media server capable of processing real-time audio and video streams over the web. In our project, we leverage Kurento to facilitate seamless communication and multimedia streaming, enhancing the interactive features and real-time capabilities of our application. Its flexibility and extensive API support enable us to integrate advanced media processing functionalities, ensuring a reliable and scalable solution for our multimedia communication needs.</p>
    <p>The <strong>Theta Camera</strong>, developed by Ricoh, is a compact and versatile device designed for capturing immersive 360-degree photos and videos. Known for its user-friendly interface and portability, it enables users to easily create and share panoramic content, making it ideal for diverse applications such as virtual tours, event documentation, and immersive storytelling.</p>
</details>

### <a name="data"></a> 3.3 System Data

<details> 
    <summary> Describe the data used in the system.</summary>
    <p>This subsection describes the data used in the system, including inputs, outputs, and data flow between components.</p>
</details>

#### <a name="inputs"></a> 3.3.1 System Inputs

<details> 
    <summary> Describe the system inputs.</summary>
    <p>This subsection details the inputs to the system, including their sources and formats.</p>
</details>

#### <a name="outputs"></a> 3.3.2 System Outputs

<details> 
    <summary> Describe the system outputs.</summary>
    <p>This subsection details the outputs of the system, including their destinations and formats.</p>
</details>

## <a name="sys-module-1"></a> 4 System Module 1

<details> 
    <summary> Provide a summary of System Module 1.</summary>
    <p>This section describes the first system module, including its components, functionalities, and design.</p>
</details>

### <a name="sd"></a> 4.1 Structural Diagrams

<details> 
    <summary> Provide structural diagrams for System Module 1.</summary>
    <p>This subsection includes structural diagrams for the first system module, illustrating the relationships between different components.</p>
</details>

#### <a name="cd"></a> 4.1.1 Class Diagram

<details> 
    <summary> Provide a class diagram for System Module 1.</summary>
    <p>This subsection includes a class diagram for the first system module, showing the classes, attributes, methods, and relationships.</p>
</details>

##### <a name="cd-description"></a>  4.1.1.1 Class Description
<details> 
    <summary> Put a summary of the section
    </summary>
    <p>This sub section should describe ...</p>
</details>

#### <a name="od"></a>  4.1.2 Object diagram
<details> 
    <summary> Put a summary of the section
    </summary>
    <p>This sub section should describe ...</p>
</details>

#### <a name="dm"></a>  4.2 Dynamic Models
<details> 
    <summary> Put a summary of the section
    </summary>
    <p>This sub section should describe ...</p>
</details>
=======
## GoNear - EDGE COMPUTING FOR 5G REMOTELY CONTROLLED ROBOT

## Design Requirement Specification Document

DIBRIS – Università di Genova, Scuola Politecnica, Software Engineering (80154)

<div align='right'> <b> Authors </b> <br> Chiara Bertolotti <br> Lorenzo Mesi <br> Soheil Samadian </div>

### REVISION HISTORY

| Version | Date | Authors | Notes |
| --- | --- | --- | --- |
| 1.0 | 6 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Based on an online meeting with the professor on April 30, 2024. |
| 1.1 | 27 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Revised according to the professor's notes on May 13, 2024. |
| 2.1 | 22 Feb 2025 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Document updates with the new goal of the project. |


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
    1. [Class Diagram](#cd)
      1. [Class Description](#cd-description)
    2. [Object Diagram](#od)
    3. [Dynamic Models](#dm)
5. [System Module 2](#sys-module-2)
  1. ...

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


</details>

### <a name="overview"></a> 1.3 Document Overview

<details> 
    <summary> Explain how the document is organized.</summary>
    <p></p>
The document is organized as follows:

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
         <li>https://wiki.seeedstudio.com/Edge/NVIDIA_Jetson/Application/Generative_AI/Whisper_on_Jetson_for_Real_Time_Speech_to_Text/</li>
        <li>https://www.cytron.io/tutorial/nvidia-jetson-orin-nanotext-to-speech-synthesis-with-f5-tts?srsltid=AfmBOopnco3KXJP-Fg5Y-n3QnsoBD-mC4a2nOQBS3RYeiBLOfPle5rBt</li>
        <li>https://jetsonhacks.com/2023/08/07/speech-ai-on-nvidia-jetson-tutorial/</li>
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
    <p>To make this process effective, we need to test different LLMs to find the most efficient one based on the architecture we have available:</p>  
    <ol>  
        <li>NVIDIA Jetson Orin Nano (8GB) with JetPack 6.2 (based on Ubuntu 22.04)</li>  
        <li>Nvidia Quadro P5000 (16GB)</li>    
    </ol>
    <p>The process of selecting the best LLM is crucial because the main requirement is to achieve a real-time response with the lowest possible latency.</p>  
</details>  

### <a name="tech"></a> 2.2 Technologies Used

<details>  
    <summary>Describe the overall architecture and the technologies used.</summary>  
    <p></p>
    <p>The project is designed using a <strong>microservices architecture</strong>, where each core functionality—Speech-to-Text (STT), Language Model Processing (LLM), and Text-to-Speech (TTS)—is encapsulated within its own independent Docker container. This modular approach allows for separate development, testing, and scaling of each component while ensuring efficient communication between them.</p>  
    <p>Once each service is built and containerized, <strong>Docker Compose</strong> is used to orchestrate and interconnect the containers, allowing them to communicate seamlessly using REST APIs (via FastAPI) or gRPC for lower latency. This setup ensures a structured, scalable, and maintainable system that can be easily deployed across various environments, including:</p>  
    <ul>
        <li><strong>Hardware:</strong> NVIDIA Jetson Orin Nano, high-performance PC servers with GPUs (e.g., Nvidia Quadro P6000).</li>  
        <li><strong>Software:</strong> Local development environments, cloud-based servers, and edge computing platforms.</li>  
    </ul>
    <p>By <strong>isolating each service</strong> within its own container, the architecture ensures:</p>
    <ul>
        <li><strong>Portability:</strong> The system can be deployed and run consistently across different platforms.</li>  
        <li><strong>Scalability:</strong> Each service can be optimized or replaced independently without affecting the entire pipeline.</li>  
        <li><strong>Flexibility:</strong> Supports both cloud and on-premise execution, adapting to different computing resources.</li>  
    </ul>
    <p><strong>The main technologies used are:</strong></p>
    <ol>  
        <li>Docker & Docker Compose – For containerization and microservice orchestration.</li>  
        <li>Python – The primary programming language for implementing the STT, LLM, and TTS services.</li>  
        <li>FastAPI – A high-performance web framework for REST API communication between services.</li>  
        <li>gRPC (optional) – To enable low-latency communication where necessary.</li>  
    </ol>
    <p>This approach ensures <strong>efficient real-time processing</strong> of speech input while maintaining a highly modular and adaptable system architecture.</p>  
</details>

### <a name="constraints"></a> 2.3 Assumptions and Constraints

<details> 
    <summary> Describe the assumptions and constraints of the project.</summary>
    <p></p>
    <p>This section outlines the assumptions and constraints that affect the design and implementation of the GoNear project. These may include hardware limitations, network conditions, and other environmental factors.</p> 
    <p> If possible it’s preferred to interact with the robot in different languages like Italian or English. The main requisite is to have a real time response with the lower latency as possible, using our jetson Orin Nano SDK 8 GB with jetpack 6.2 (based on ubuntu 22.04). If possible it’s preferred to run the STT and TTS locally on the Jetson Orin 8 GB, if it is not possible, then calling API toward the models running on our PC server having a Nvidia Quadro P6000 card with 24 GB, together with the LLM (open source).</p>
</details>

## <a name="system-overview"></a> 3 System Overview

<details> 
    <summary> Provide a summary of the system overview.</summary>
    <p></p>
    <p>This section gives a high-level overview of the GoNear system, including its architecture, interfaces, and data management.</p>
</details>

### <a name="architecture"></a> 3.1 System Architecture

<details> 
    <summary> Describe the system architecture in detail.</summary>
    <p></p>
    <p>This subsection provides a detailed description of the system architecture, including the various components and their interactions.</p>
</details>

### <a name="interfaces"></a> 3.2 System Interfaces

<details> 
    <summary> Describe the system interfaces.</summary>
    <p></p>
    <p>This subsection details the interfaces between different system components, including hardware and software interfaces.</p>
</details>

### <a name="data"></a> 3.3 System Data

<details> 
    <summary> Describe the data used in the system.</summary>
    <p></p>
    <p>This subsection describes the data used in the system, including inputs, outputs, and data flow between components.</p>
</details>

#### <a name="inputs"></a> 3.3.1 System Inputs

<details> 
    <summary> Describe the system inputs.</summary>
    <p></p>
    <p>This subsection details the inputs to the system, including their sources and formats.</p>
</details>

#### <a name="outputs"></a> 3.3.2 System Outputs

<details> 
    <summary> Describe the system outputs.</summary>
    <p></p>
    <p>This subsection details the outputs of the system, including their destinations and formats.</p>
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
    <p>This subsection includes structural diagrams for the first system module, illustrating the relationships between different components.</p>
</details>

#### <a name="cd"></a> 4.1.1 Class Diagram

<details> 
    <summary> Provide a class diagram for System Module 1.</summary>
    <p></p>
    <p>This subsection includes a class diagram for the first system module, showing the classes, attributes, methods, and relationships.</p>
</details>

##### <a name="cd-description"></a> 4.1.1.1 Class Description

<details> 
    <summary> Put a summary of the section
    </summary>
    <p>This sub section should describe ...</p>
</details>

#### <a name="od"></a> 4.1.2 Object diagram

<details> 
    <summary> Put a summary of the section
    </summary>
    <p>This sub section should describe ...</p>
</details>

#### <a name="dm"></a> 4.2 Dynamic Models

<details> 
    <summary> Put a summary of the section
    </summary>
    <p>This sub section should describe ...</p>
</details>
>>>>>>> master/main
