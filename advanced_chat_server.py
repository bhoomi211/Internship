"""
Advanced Chat Server - Advanced Level
Features: Authentication, Multiple Rooms, Message History, Encryption
"""

import socket
import threading
import json
import sqlite3
import hashlib
import base64
from datetime import datetime
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class AdvancedChatServer:
    def __init__(self, host='localhost', port=8888):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.clients = {}  # {username: (socket, room)}
        self.rooms = {'General': [], 'Technology': [], 'Gaming': [], 'Random': []}
        self.init_database()
        self.init_encryption()
        
    def init_database(self):
        """Initialize SQLite database for users and messages"""
        self.db = sqlite3.connect('chat_database.db', check_same_thread=False)
        cursor = self.db.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Messages table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                room TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.db.commit()
    
    def init_encryption(self):
        """Initialize encryption key"""
        # Generate a key for encryption (in production, use secure key management)
        password = b"chat_app_secret_key_2024"
        salt = b"chat_app_salt_2024"
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password))
        self.cipher = Fernet(key)
    
    def hash_password(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, password):
        """Register a new user"""
        try:
            cursor = self.db.cursor()
            password_hash = self.hash_password(password)
            cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)',
                         (username, password_hash))
            self.db.commit()
            return True, "Registration successful!"
        except sqlite3.IntegrityError:
            return False, "Username already exists!"
        except Exception as e:
            return False, f"Registration failed: {str(e)}"
    
    def authenticate_user(self, username, password):
        """Authenticate a user"""
        try:
            cursor = self.db.cursor()
            password_hash = self.hash_password(password)
            cursor.execute('SELECT * FROM users WHERE username = ? AND password_hash = ?',
                         (username, password_hash))
            return cursor.fetchone() is not None
        except Exception as e:
            return False
    
    def save_message(self, username, room, message):
        """Save message to database"""
        try:
            cursor = self.db.cursor()
            cursor.execute('INSERT INTO messages (username, room, message) VALUES (?, ?, ?)',
                         (username, room, message))
            self.db.commit()
        except Exception as e:
            print(f"Error saving message: {e}")
    
    def get_message_history(self, room, limit=50):
        """Get message history for a room"""
        try:
            cursor = self.db.cursor()
            cursor.execute('''
                SELECT username, message, timestamp 
                FROM messages 
                WHERE room = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (room, limit))
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching history: {e}")
            return []
    
    def start_server(self):
        """Start the chat server"""
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(10)
            print(f"Advanced Chat Server started on {self.host}:{self.port}")
            print("Waiting for clients to connect...")
            
            while True:
                client_socket, address = self.server_socket.accept()
                print(f"New connection from {address}")
                
                # Handle client in a separate thread
                thread = threading.Thread(target=self.handle_client, args=(client_socket, address))
                thread.daemon = True
                thread.start()
                
        except Exception as e:
            print(f"Error starting server: {e}")
        finally:
            self.server_socket.close()
            self.db.close()
    
    def handle_client(self, client_socket, address):
        """Handle client connection"""
        username = None
        room = None
        
        try:
            while True:
                data = client_socket.recv(4096).decode('utf-8')
                if not data:
                    break
                
                try:
                    message = json.loads(data)
                    msg_type = message.get('type')
                    
                    if msg_type == 'register':
                        username = message.get('username')
                        password = message.get('password')
                        success, response = self.register_user(username, password)
                        response_msg = json.dumps({
                            'type': 'register_response',
                            'success': success,
                            'message': response
                        })
                        client_socket.send(response_msg.encode('utf-8'))
                        
                    elif msg_type == 'login':
                        username = message.get('username')
                        password = message.get('password')
                        if self.authenticate_user(username, password):
                            # Send available rooms
                            response_msg = json.dumps({
                                'type': 'login_response',
                                'success': True,
                                'message': 'Login successful!',
                                'rooms': list(self.rooms.keys())
                            })
                            client_socket.send(response_msg.encode('utf-8'))
                        else:
                            response_msg = json.dumps({
                                'type': 'login_response',
                                'success': False,
                                'message': 'Invalid username or password!'
                            })
                            client_socket.send(response_msg.encode('utf-8'))
                            username = None
                    
                    elif msg_type == 'join_room':
                        if username:
                            room = message.get('room', 'General')
                            if room not in self.rooms:
                                self.rooms[room] = []
                            
                            self.clients[username] = (client_socket, room)
                            if username not in self.rooms[room]:
                                self.rooms[room].append(username)
                            
                            # Send message history
                            history = self.get_message_history(room)
                            history_data = [{'username': h[0], 'message': h[1], 'timestamp': h[2]} 
                                          for h in reversed(history)]
                            
                            response_msg = json.dumps({
                                'type': 'room_joined',
                                'room': room,
                                'users': self.rooms[room],
                                'history': history_data
                            })
                            client_socket.send(response_msg.encode('utf-8'))
                            
                            # Notify others in room
                            self.broadcast_to_room(room, {
                                'type': 'user_joined',
                                'username': username
                            }, username)
                    
                    elif msg_type == 'message':
                        if username and room:
                            msg_content = message.get('message', '')
                            # Encrypt message
                            encrypted_msg = self.cipher.encrypt(msg_content.encode()).decode()
                            
                            # Save to database
                            self.save_message(username, room, msg_content)
                            
                            # Broadcast to room
                            timestamp = datetime.now().strftime("%H:%M:%S")
                            self.broadcast_to_room(room, {
                                'type': 'message',
                                'username': username,
                                'message': encrypted_msg,
                                'timestamp': timestamp
                            }, username)
                    
                    elif msg_type == 'leave_room':
                        if username and room:
                            if username in self.rooms[room]:
                                self.rooms[room].remove(username)
                            if username in self.clients:
                                del self.clients[username]
                            
                            self.broadcast_to_room(room, {
                                'type': 'user_left',
                                'username': username
                            }, username)
                            
                except json.JSONDecodeError:
                    continue
                    
        except Exception as e:
            print(f"Error handling client {username}: {e}")
        finally:
            if username:
                self.remove_client(username, room)
    
    def broadcast_to_room(self, room, message, sender_username):
        """Broadcast message to all users in a room"""
        if room not in self.rooms:
            return
        
        message_json = json.dumps(message)
        for username in self.rooms[room]:
            if username != sender_username and username in self.clients:
                try:
                    client_socket, _ = self.clients[username]
                    client_socket.send(message_json.encode('utf-8'))
                except:
                    # Remove broken connections
                    if username in self.rooms[room]:
                        self.rooms[room].remove(username)
                    if username in self.clients:
                        del self.clients[username]
    
    def remove_client(self, username, room):
        """Remove client from server"""
        if room and username in self.rooms.get(room, []):
            self.rooms[room].remove(username)
        if username in self.clients:
            del self.clients[username]
        print(f"{username} disconnected")

if __name__ == "__main__":
    server = AdvancedChatServer(host='localhost', port=8888)
    server.start_server()


