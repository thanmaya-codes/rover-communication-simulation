import random
import time

# Packet loss probability (30%)
PACKET_LOSS_RATE = 0.3

# Example rover data packets
packets = [
    {"id": 1, "data": "Temperature: 24C"},
    {"id": 2, "data": "Battery: 78%"},
    {"id": 3, "data": "GPS: 12.9717, 77.5948"},
    {"id": 4, "data": "Camera Image Frame"},
    {"id": 5, "data": "Soil Composition Data"}
]

def transmit_packet(packet):
    """
    Simulates transmission of a packet.
    Returns True if packet arrives successfully,
    False if packet is lost.
    """

    loss_event = random.random()

    if loss_event < PACKET_LOSS_RATE:
        return False
    else:
        return True


def send_packets():

    for packet in packets:

        packet_id = packet["id"]
        payload = packet["data"]

        success = False
        attempts = 0

        print("\n---------------------------")
        print(f"Sending Packet {packet_id}")
        print(f"Payload: {payload}")

        while not success:

            attempts += 1
            print(f"Attempt {attempts}...")

            success = transmit_packet(packet)

            if success:
                print(f"ACK received for Packet {packet_id}")
                print("Transmission successful")

            else:
                print(f"Packet {packet_id} lost!")
                print("Retrying transmission...")
                time.sleep(1)


if __name__ == "__main__":
    print("=== Rover Communication Simulation ===")
    send_packets()
    print("\nAll packets transmitted successfully.")