"""
Author: Danielle Lieberman
Program name: client
Description: gets a 4 letter command from the user and sends it to the server
Date: 28.10.25
"""
import socket
import os
import logging


MAX_PACKET = 1024
PORT = 2009
LOG_DIR = "log"
LOG_FILE_CLIENT = os.path.join(LOG_DIR, "client.log")
VALID_COMMANDS = ["TIME", "NAME", "RAND", "EXIT"]


def main():
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        my_socket.connect(('127.0.0.1', PORT))
        logging.info(f"Connected to server at 127.0.0.1:{PORT}")
        print("Connected to server. Available commands: TIME, NAME, RAND, EXIT")

        while True:
            command = input("Please enter a command: ").strip().upper()
            if not command:
                continue

            try:
                assert command in VALID_COMMANDS, f"Invalid command: {command}"
            except AssertionError as ae:
                print(ae)
                logging.warning(str(ae))
                continue

            my_socket.send(command.encode())
            logging.info(f"Sent command: {command}")

            response = my_socket.recv(MAX_PACKET).decode()
            logging.info(f"Received response: {response}")
            print("Server response:", response)

            if command == "EXIT":
                logging.info("Disconnected from server by user request")
                print("Disconnected from server")
                break

    except socket.error as err:
        print("Socket error:", err)
        logging.error(f"Socket error: {err}")

    except Exception as e:
        print("Unexpected error:", e)
        logging.exception(f"Unexpected error: {e}")

    finally:
        my_socket.close()
        logging.info("Socket closed")


if __name__ == "__main__":
    # create folder if it doesn't exist
    if not os.path.isdir(LOG_DIR):
        os.makedirs(LOG_DIR)

    # Configure logging: save all messages to a file
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filename=LOG_FILE_CLIENT,
        filemode="a"
    )
    main()
