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

