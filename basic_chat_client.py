"""
Basic Chat Client - Beginner Level
A simple text-based chat client that connects to the server
"""

import socket
import threading
import sys

class ChatClient:
    def __init__(self, host='localhost', port=8888):
        self.host = host
        self.port = port
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.running = True
        
    def connect(self):
        """Connect to the chat server"""
        try:
            self.client_socket.connect((self.host, self.port))
            print("Connected to chat server!")
            
            # Receive username request
            server_message = self.client_socket.recv(1024).decode('utf-8')
            if server_message == "USERNAME":
                username = input("Enter your username: ")
                self.client_socket.send(username.encode('utf-8'))
                self.username = username
            else:
                print("Server error: Expected username request")
                return False
            
            # Start receiving messages in a separate thread
            receive_thread = threading.Thread(target=self.receive_messages)
            receive_thread.daemon = True
            receive_thread.start()
            
            # Send messages in main thread
            self.send_messages()
            
        except Exception as e:
            print(f"Error connecting to server: {e}")
            return False
        finally:
            self.client_socket.close()
    
    def receive_messages(self):
        """Receive messages from server"""
        while self.running:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if not message:
                    break
                print(f"\n{message}")
                print(f"{self.username}: ", end="", flush=True)
            except:
                print("\nDisconnected from server")
                self.running = False
                break
    
    def send_messages(self):
        """Send messages to server"""
        print(f"\nWelcome, {self.username}! Type 'QUIT' to exit.\n")
        print(f"{self.username}: ", end="", flush=True)
        
        while self.running:
            try:
                message = input()
                if message.upper() == "QUIT":
                    self.client_socket.send("QUIT".encode('utf-8'))
                    self.running = False
                    break
                elif message.strip():
                    self.client_socket.send(message.encode('utf-8'))
                    print(f"{self.username}: ", end="", flush=True)
            except KeyboardInterrupt:
                self.client_socket.send("QUIT".encode('utf-8'))
                self.running = False
                break
            except Exception as e:
                print(f"Error sending message: {e}")
                break

if __name__ == "__main__":
    if len(sys.argv) > 1:
        host = sys.argv[1]
        port = int(sys.argv[2]) if len(sys.argv) > 2 else 8888
    else:
        host = 'localhost'
        port = 8888
    
    client = ChatClient(host=host, port=port)
    client.connect()


