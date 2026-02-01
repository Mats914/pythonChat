# pythonChat 🐍💬

A simple GUI chat application using Python, Tkinter, and MongoDB.

## Features

- Real-time message updates (polling every second)
- Username support
- Timestamp for each message
- Input validation (max 500 characters, no empty messages)
- Error handling for MongoDB connection issues
- Scrollable message history
## Requirements

- Python 3.8+
- MongoDB running (locally or remote)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/pythonChat.git
   cd pythonChat
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder:
   ```
   MONGO_URI=mongodb://localhost:27017/
   ```

4. Run the application:
   ```bash
   python app.py
   ```
