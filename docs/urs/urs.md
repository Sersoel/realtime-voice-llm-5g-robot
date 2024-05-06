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
| 1.0 | 6 May 2024 | Soheil Samadian, Chiara Bertolotti, Lorenzo Mesi | Based on online meeting with the professor on April 30, 2024 |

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

[First Meeting with Ericsson on April 8th, 2024](/docs/ref/First%20Meeting%20with%20Ericsson%20on%20April%208th%2C%202024.md)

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
| 1.0 | Containerization of Application Components to Facilitate Deployment and Scalability | M |
| 2.0 | Providing User-Friendly Interface Setup and Navigation | M |
| 3.0 | Protocol Implementation for Network Communication to Handle Scenarios Such as Connection Loss and Recovery | M |
| 4.0 | Proceeding with the Implementation of the Solution onto the 5G Router, Ensuring Compatibility and Efficiency | M |
| 5.0 | Python is Designated as the Principal Programming Language for the Development on Jetson | M |
| 6.0 | Conducting a Comprehensive Analysis of the Codebase to Understanding its Functionalities and Identifying Areas for Improvement | D |
| 7.0 | Integration of YOLO Version 4 for Object Detection | D |

<a name="non-functional-requirements"></a>

### 3.3 Non-Functional Requirements 

| ID | Description | Priority |
| --------------- | ----------- | ---------- | 
| 1.0 | Efficient Heat Management for Commercial Camera | E |
| 2.0 | Robust Communication between Arduino and Jetson | O |
| 3.0 | Optimization of Throttle and Steering Functionalities | E |
| 4.0 | Enhanced Error Handling Mechanisms to Ensure Robust Performance | D |
| 5.0 | Provide a Suggestion for Updating the Hardware Interface between Arduino and Jetson (Serial Port) to Address Compatibility Issues | O |
