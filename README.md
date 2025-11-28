# Chat Application - Python Project

A comprehensive chat application project with both basic and advanced implementations, featuring real-time messaging, user authentication, multiple chat rooms, message history, emoji support, and encryption.

## Project Overview

This project demonstrates both beginner and advanced Python programming concepts, including:
- **Networking**: Socket programming for real-time communication
- **GUI Development**: Tkinter for user interface
- **Database**: SQLite for data persistence
- **Security**: Password hashing and message encryption
- **Multi-threading**: Concurrent client handling

## Features

### Basic Version (Beginner Level)
- ✅ Simple client-server architecture
- ✅ Real-time text messaging
- ✅ Multiple clients support
- ✅ Command-line interface
- ✅ Username-based identification
- ✅ Timestamped messages

### Advanced Version (Advanced Level)
- ✅ **User Authentication**: Registration and login system
- ✅ **Multiple Chat Rooms**: Join different chat rooms (General, Technology, Gaming, Random)
- ✅ **Message History**: Persistent message storage with SQLite
- ✅ **GUI Interface**: Modern Tkinter-based interface
- ✅ **Emoji Support**: Emoji picker with 100+ emojis
- ✅ **Message Encryption**: End-to-end encryption using Fernet (symmetric encryption)
- ✅ **Notifications**: System beep for new messages
- ✅ **Online Users**: Display users currently in the room
- ✅ **Secure Password Storage**: SHA-256 password hashing

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone or download the project files**

2. **Install dependencies for advanced version:**
   ```bash
   pip install -r requirements.txt
   ```

3. **For basic version, no additional dependencies are needed** (uses only Python standard library)

## Usage

### Basic Version (Command Line)

1. **Start the server:**
   ```bash
   python basic_chat_server.py
   ```

2. **Start client(s) in separate terminals:**
   ```bash
   python basic_chat_client.py
   ```
   Or specify server address:
   ```bash
   python basic_chat_client.py localhost 8888
   ```

3. **Enter username when prompted**

4. **Start chatting! Type 'QUIT' to exit**

### Advanced Version (GUI)

1. **Start the advanced server:**
   ```bash
   python advanced_chat_server.py
   ```

2. **Start the GUI client:**
   ```bash
   python advanced_chat_client.py
   ```

3. **Register a new account:**
   - Enter username and password
   - Click "Register"
   - Wait for confirmation

4. **Login:**
   - Enter your username and password
   - Click "Login"
   - Select a chat room from the list
   - Start chatting!

5. **Features in GUI:**
   - Click on room names to switch rooms
   - Click emoji button (😀) to insert emojis
   - View online users in the left panel
   - Messages are automatically saved and displayed in history

## Project Structure

```
.
├── basic_chat_server.py      # Basic server implementation
├── basic_chat_client.py      # Basic client implementation
├── advanced_chat_server.py   # Advanced server with authentication
├── advanced_chat_client.py   # Advanced GUI client
├── requirements.txt          # Python dependencies
├── README.md                # This file
└── chat_database.db         # SQLite database (created automatically)
```

## Key Concepts Demonstrated

### Networking
- **Socket Programming**: TCP sockets for client-server communication
- **Multi-threading**: Handle multiple clients concurrently
- **JSON Protocol**: Structured message format for advanced version

### Database
- **SQLite Integration**: Store users and messages
- **SQL Queries**: User authentication and message retrieval
- **Data Persistence**: Message history across sessions

### Security
- **Password Hashing**: SHA-256 for secure password storage
- **Message Encryption**: Fernet symmetric encryption
- **Key Derivation**: PBKDF2 for encryption key generation

### GUI Development
- **Tkinter**: Cross-platform GUI framework
- **Event-driven Programming**: Button clicks, listbox selection
- **Threading in GUI**: Non-blocking network operations

## Security Notes

⚠️ **Important**: This is an educational project. For production use:
- Use stronger encryption methods
- Implement secure key management
- Add SSL/TLS for network communication
- Use bcrypt or Argon2 for password hashing
- Implement proper session management
- Add input validation and sanitization
- Implement rate limiting

## Troubleshooting

### Port Already in Use
If you get "Address already in use" error:
- Change the port number in the server code
- Or close the application using that port

### Connection Refused
- Make sure the server is running before starting clients
- Check firewall settings
- Verify server address and port

### Import Errors
- Install missing packages: `pip install -r requirements.txt`
- Ensure Python 3.7+ is being used

## Future Enhancements

Possible improvements for the advanced version:
- [ ] File sharing (images, documents)
- [ ] Voice messages
- [ ] Video calls
- [ ] Private messaging
- [ ] Message search functionality
- [ ] Custom themes
- [ ] Desktop notifications
- [ ] SSL/TLS encryption
- [ ] User profiles and avatars
- [ ] Message reactions
- [ ] Read receipts

## Contributing

This is an educational project. Feel free to:
- Add new features
- Improve security
- Enhance UI/UX
- Fix bugs
- Add documentation

## License

This project is for educational purposes.

## Author

Created for Python Programming Course - 5th Semester Project

## Acknowledgments

- Python Socket Programming
- Tkinter GUI Framework
- Cryptography Library
- SQLite Database

---

**Note**: Make sure to run the server before starting any clients. The server must be running for clients to connect.


