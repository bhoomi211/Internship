"""
Basic Chat Server - Beginner Level
A simple text-based chat server that handles multiple clients
"""

import socket
import threading
from datetime import datetime

class ChatServer:
    def __init__(self, host='localhost', port=8888):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.clients = []
        self.usernames = []
        
    def start_server(self):
        """Start the chat server"""
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            print(f"Server started on {self.host}:{self.port}")
            print("Waiting for clients to connect...")
            
            while True:
                client_socket, address = self.server_socket.accept()
                print(f"New connection from {address}")
                
                # Request username from client
                client_socket.send("USERNAME".encode('utf-8'))
                username = client_socket.recv(1024).decode('utf-8')
                
                self.usernames.append(username)
                self.clients.append(client_socket)
                
                # Notify all clients about new user
                self.broadcast_message(f"{username} joined the chat!", client_socket)
                print(f"{username} connected from {address}")
                
                # Start thread for this client
                thread = threading.Thread(target=self.handle_client, args=(client_socket, username))
                thread.daemon = True
                thread.start()
                
        except Exception as e:
            print(f"Error starting server: {e}")
        finally:
            self.server_socket.close()
    
    def handle_client(self, client_socket, username):
        """Handle messages from a client"""
        try:
            while True:
                message = client_socket.recv(1024).decode('utf-8')
                if not message:
                    break
                
                if message == "QUIT":
                    break
                
                # Format message with timestamp and username
                timestamp = datetime.now().strftime("%H:%M:%S")
                formatted_message = f"[{timestamp}] {username}: {message}"
                print(formatted_message)
                
                # Broadcast to all clients
                self.broadcast_message(formatted_message, client_socket)
                
        except Exception as e:
            print(f"Error handling client {username}: {e}")
        finally:
            self.remove_client(client_socket, username)
    
    def broadcast_message(self, message, sender_socket):
        """Broadcast message to all clients except sender"""
        for client in self.clients:
            if client != sender_socket:
                try:
                    client.send(message.encode('utf-8'))
                except:
                    # Remove broken connections
                    self.clients.remove(client)
    
    def remove_client(self, client_socket, username):
        """Remove client from server"""
        if client_socket in self.clients:
            self.clients.remove(client_socket)
        if username in self.usernames:
            self.usernames.remove(username)
        
        client_socket.close()
        leave_message = f"{username} left the chat!"
        print(leave_message)
        self.broadcast_message(leave_message, client_socket)

if __name__ == "__main__":
    server = ChatServer(host='localhost', port=8888)
    server.start_server()


