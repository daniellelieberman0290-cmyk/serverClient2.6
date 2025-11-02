"""
Author: Danielle Lieberman
Program name: server
Description: A server that listens for clients and responds to 4 byte commands TIME, NAME, RAND, EXIT
Date: 28.10.25
"""


import socket
import datetime
import random
import os
import logging


MAX_PACKET = 1024
QUEUE_LEN = 1
PORT = 2009
LOG_DIR = "log"
LOG_FILE_SERVER = os.path.join(LOG_DIR, "server.log")


def handle_client(client_socket, client_address):
    """
        Handles communication with a single connected client
        Parameters:
            client_socket: The connected client's socket
            client_address: The IP address and port of the client
    """
    logging.info("Client connected from " + str(client_address))

    try:
        while True:
            # Receive data from the client - up to MAX_PACKET bytes or until the client finishes sending
            request = client_socket.recv(MAX_PACKET).decode().strip().upper()
            if not request:
                logging.warning("Client disconnected without sending EXIT")
                break

            logging.info("Received command: " + request)

            # Handle supported commands
            if request == "TIME":
                response = datetime.datetime.now().strftime("%H:%M:%S")

            elif request == "NAME":
                response = "Danielle"

            elif request == "RAND":
                response = str(random.randint(1, 10))

            elif request == "EXIT":
                response = "Goodbye!"
                client_socket.send(response.encode())
                logging.info("Client requested disconnection.")
                break

            else:
                response = "Unknown command"
                logging.warning("Unknown command received: " + request)

            # Send response to the client
            client_socket.send(response.encode())
            logging.debug("Sent response to client: " + response)

    except socket.error as err:
        logging.error("Socket error while handling client: " + str(err))

    except Exception as e:
        logging.exception("Unexpected error while handling client: " + str(e))

    finally:
        client_socket.close()
        logging.info("Connection with " + str(client_address) + " closed.")


def main():
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        my_socket.bind(('0.0.0.0', PORT))
        my_socket.listen(QUEUE_LEN)
        logging.info("Server is up and listening")

        # Infinite loop – server is always ready for new clients
        while True:
            try:
                client_socket, client_address = my_socket.accept()
                handle_client(client_socket, client_address)
                # Once a client disconnects — wait for the next one
                logging.info("Server is ready for a new client.")

            except socket.error as err:
                logging.error("Socket error while accepting new client: " + str(err))

            except Exception as e:
                logging.exception("Unexpected error while accepting client: " + str(e))

    except socket.error as err:
        logging.critical("Socket error while initializing server: " + str(err))

    except Exception as e:
        logging.exception("Unexpected error while running server: " + str(e))


if __name__ == "__main__":
    # create folder if it doesn't exist
    if not os.path.isdir(LOG_DIR):
        os.makedirs(LOG_DIR)

    # Configure logging: save all messages to a file
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filename=LOG_FILE_SERVER,
        filemode="a"
    )

    main()
