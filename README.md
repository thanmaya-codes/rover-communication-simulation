# Rover Communication Simulation

## Project Overview

This project simulates communication between a rover and a base station.
The rover sends data packets containing sensor information. During transmission, some packets may be lost due to noise or signal interference.

The program simulates packet loss and implements a retry mechanism to ensure reliable data transmission.

This project was developed as part of the **Computational Intelligence (CCI) recruitment task for IRC 2027**.

---

## Objective

The objective of this project is to demonstrate how communication systems handle unreliable transmission channels by:

* Dividing data into packets
* Simulating packet loss during transmission
* Implementing a retry mechanism until successful delivery
* Providing acknowledgement for received packets

---

## Technologies Used

* Python 3
* Random module (for packet loss simulation)

---

## Project Structure

```
rover-communication-simulation
│
├── packet_communication.py
└── README.md
```

**packet_communication.py**
Main program that simulates packet transmission, packet loss, and retry mechanism.

---

## How the System Works

1. The rover generates data packets containing sensor information.
2. Each packet is transmitted to the base station.
3. A random probability introduces packet loss (simulating communication noise).
4. If a packet is lost, the system retries transmission.
5. Once the base station receives the packet, an acknowledgment (ACK) is generated.

This simulates basic reliable communication protocols used in robotics and space systems.

---

## Example Data Packets

Example rover packets used in the simulation:

* Temperature data
* Battery status
* GPS location
* Camera frame
* Soil composition data

---

## How to Run the Project

1. Install Python on your system.
2. Open the project folder in **Visual Studio Code**.
3. Run the following command in the terminal:

```
python packet_communication.py
```

4. The terminal will display packet transmission attempts, packet loss events, and successful acknowledgements.

---

## Example Output

```
Sending Packet 1
Payload: Temperature: 24C
Attempt 1...
Packet lost! Retrying...

Attempt 2...
ACK received for Packet 1
Transmission successful
```

---

## Future Improvements

Possible improvements to this project include:

* Visualizing packet transmission statistics
* Implementing advanced communication protocols
* Simulating real network communication between two systems
* Adding graphical simulation of rover data transmission

---

## Author

Thanmaya c c
Electronics and Communication Engineering Student
IRC 2027 CCI Recruitment Submission
