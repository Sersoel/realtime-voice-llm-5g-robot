### User Requirements Specification Document
#### DIBRIS – Università di Genova. Scuola Politecnica, Software Engineering Course 80154

**VERSION : 1.0**

**Authors**  
- Soheil Samadian, student id number s5893603, email shl.smdn@gmail.com (University email s5893603@studenti.unige.it)
- Chiara Bertolotti, student id number s4993342, email bertolottichiara@libero.it (University email s4993342@studenti.unige.it)
- Lorenzo Mesi, student id number s5070110, email mesilorenzo@gmail.com (University email s5070110@studenti.unige.it)

**REVISION HISTORY**

| Version    | Date        | Authors      | Notes        |
| ----------- | ----------- | ----------- | ----------- |
| 1.0 | 6 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Based on an online meeting with the professor on April 30, 2024. |
| 1.1 | 27 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Revised according to the professor's notes on May 13, 2024. |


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
| ------- | ---------- |
| 5G | The Fifth-generation Technology Standard for Cellular Networks |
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
| UI | User Interface |
| WebRTC | Web Real-Time Communication |
| YOLO | You Only Look Once (Object Detection Algorithm) |


<a name="references"></a>

### 1.3 References 

[README](/docs/ref/README.md)

<a name="system-description"></a>

## 2. System Description

<a name="context-and-motivation"></a>

### 2.1 Context and Motivation

The GoNear project aims to develop a web-based application utilizing WebRTC technology for real-time communication, integrated with hardware components such as Arduino and Jetson. The motivation behind this project is to create a scalable and user-friendly solution for efficient communication in various scenarios.

**GoNear Project Introduction:**

GoNear is an ongoing project initiated within the Innovation Garage Lab, focusing on developing a self-balanced robot remotely controlled by a VR headset. Leveraging edge computing and 5G connectivity, the project aims to enhance the robot's performance and resilience. The application primarily utilizes Python for development, with video streaming employing a GStreamer pipeline. Network protocols such as RTP and WebRTC are integral components of the project.

<a name="project-objectives"></a>

### 2.2 Project Objectives 

The key objectives of the GoNear project are as follows:

1. Containerizing the robot application using Docker to ensure seamless deployment and scalability, while providing a user-friendly solution with easy setup and navigation.
2. Enhancing the robustness of the application by optimizing the start-up sequence and implementing mechanisms for recovery from failure.
3. Investigating the feasibility of porting the robot application to a 5G router capable of supporting containerization.
4. Proceeding with the implementation of the solution onto the 5G router, ensuring compatibility and efficiency.
5. Implementing a protocol for network communication to handle scenarios such as connection loss and recovery.

<a name="requirements"></a>

## 3. Requirements

| Priority | Meaning | 
| --------------- | ----------- | 
| M | **Mandatory:**   |
| D | **Desirable:** |
| O | **Optional:**    |
| E | **Future Enhancement:** |

<a name="stakeholders"></a>

### 3.1 Stakeholders

The stakeholders involved in the GoNear project include:

- Developers: Responsible for the development and maintenance of the application.
- Ericsson: The primary designer and developer for the GoNear project, inviting additional developers to contribute towards its improvement, while providing guidance and insights for project optimization to enhance its performance.
- End Users: Individuals utilizing the GoNear application for real-time communication purposes.

<a name="functional-requirements"></a>

### 3.2 Functional Requirements 

| ID | Description | Priority |
| --------------- | ----------- | ---------- | 
| 3.2.1 | Containerize individual application components using Docker to ensure consistent environments, simplify deployment, and improve scalability. This includes creating Dockerfiles for each component, setting up Docker Compose for multi-container applications, and ensuring seamless integration with orchestration tools like Kubernetes. | M |
| 3.2.2 | Design and implement an intuitive graphical user interface (GUI) with easy-to-navigate menus, clear labels, and accessible setup options. | M |
| 3.2.3 | Protocol Implementation for Network Communication to Handle Scenarios Such as Connection Loss and Recovery. This involves implementing retry mechanisms and failover procedures to ensure continuous operation | M |
| 3.2.4 | Deploy the solution onto the 5G router, ensuring compatibility and efficiency. This includes configuring the router settings, optimizing the software to leverage 5G capabilities, and performing thorough testing to validate performance under various network conditions. | M |
| 3.2.5 | Python is Designated as the Principal Programming Language for the Development on Jetson | M |
| 3.2.6 | Integrate YOLO for object detection, updating to the latest version (currently Version 10) from Version 4 if necessary. | D |

<a name="non-functional-requirements"></a>

### 3.3 Non-Functional Requirements 

| ID | Description | Priority |
| --------------- | ----------- | ---------- | 
| 3.1.1 | Robust Communication between Arduino and Jetson | O |
| 3.1.2 | Optimize throttle and steering functionalities. This requires fine-tuning control algorithms, ensuring precise and responsive handling, and performing extensive testing to achieve smooth operation under various conditions. | E |
| 3.1.3 | Enhance error handling mechanisms to ensure robust performance. This includes implementing comprehensive logging, setting up alert systems for critical errors, and designing fail-safe mechanisms to maintain system stability during unexpected failures. | D |
| 3.1.4 | Provide a Suggestion for Updating the Hardware Interface between Arduino and Jetson (Serial Port) to Address Compatibility Issues | O |
