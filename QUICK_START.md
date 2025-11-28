# Quick Start Guide

## Basic Chat Application (Beginner Level)

### Step 1: Start the Server
Open a terminal and run:
```bash
python basic_chat_server.py
```
You should see: `Server started on localhost:8888`

### Step 2: Start Client(s)
Open one or more new terminals and run:
```bash
python basic_chat_client.py
```

### Step 3: Enter Username
When prompted, enter a username for each client.

### Step 4: Start Chatting!
Type your messages and press Enter. Messages will appear in all connected clients.

### Step 5: Exit
Type `QUIT` and press Enter to disconnect.

---

## Advanced Chat Application (Advanced Level)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start the Server
Open a terminal and run:
```bash
python advanced_chat_server.py
```
You should see: `Advanced Chat Server started on localhost:8888`

### Step 3: Start the Client
Open a new terminal and run:
```bash
python advanced_chat_client.py
```

### Step 4: Register a New Account
1. Enter a username and password
2. Click "Register" button
3. Wait for confirmation message

### Step 5: Login
1. Enter your username and password
2. Click "Login" button
3. You'll be automatically joined to the "General" room

### Step 6: Chat Features
- **Switch Rooms**: Click on any room name in the left panel
- **Send Messages**: Type in the message box and press Enter or click Send
- **Add Emojis**: Click the emoji button (😀) to open emoji picker
- **View Users**: See online users in the left panel
- **Message History**: Previous messages are automatically loaded

### Step 7: Logout
Click the "Logout" button to disconnect and return to login screen

---

## Troubleshooting

### "Address already in use" Error
- Another application is using port 8888
- Close other chat servers or change the port in the code

### "Connection refused" Error
- Make sure the server is running first
- Check that you're using the correct server address

### Import Errors
- Run: `pip install -r requirements.txt`
- Make sure you're using Python 3.7 or higher

### GUI Not Showing
- Make sure Tkinter is installed: `sudo apt-get install python3-tk` (Linux)
- On Windows/Mac, Tkinter should be included with Python

---

## Testing with Multiple Clients

### Basic Version:
1. Start the server
2. Open multiple terminal windows
3. Run `python basic_chat_client.py` in each terminal
4. Enter different usernames
5. Start chatting between clients

### Advanced Version:
1. Start the server
2. Run `python advanced_chat_client.py` multiple times
3. Register different accounts or login with different users
4. Join the same room to chat together
5. Try different rooms to see room-based messaging

---

## Project Structure Explanation

- **basic_chat_server.py**: Simple server for command-line chat
- **basic_chat_client.py**: Simple client for command-line chat
- **advanced_chat_server.py**: Advanced server with authentication, rooms, database
- **advanced_chat_client.py**: GUI client with all advanced features
- **chat_database.db**: SQLite database (created automatically)
- **requirements.txt**: Python package dependencies

---

## Key Learning Points

1. **Socket Programming**: Learn how clients and servers communicate
2. **Multi-threading**: Handle multiple clients simultaneously
3. **Database Integration**: Store and retrieve chat history
4. **GUI Development**: Create user-friendly interfaces
5. **Security**: Password hashing and message encryption
6. **JSON Protocol**: Structured data exchange

---

Enjoy your chat application! 🚀


