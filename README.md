# pythonChat 🐍💬

A simple desktop chat application built with Python, Tkinter, and MongoDB. Users can send and receive messages in real-time through a local MongoDB database.

## Features

- **Real-time updates** — Messages refresh every second via polling
- **Username support** — Set a custom name for your messages
- **Timestamps** — Each message displays date and time
- **Input validation** — Max 500 characters, empty messages are rejected
- **Error handling** — Clear feedback when MongoDB connection fails
- **Scrollable history** — View all messages with built-in scroll
- **Cross-platform** — Runs on Windows, macOS, and Linux

## Tech Stack

- **Python 3.8+** — Core language
- **Tkinter** — GUI framework (included with Python)
- **MongoDB** — NoSQL database for message storage
- **PyMongo** — MongoDB driver for Python
- **python-dotenv** — Environment variable management

## Prerequisites

Before running the application, ensure you have:

1. **Python 3.8 or higher** — [Download Python](https://www.python.org/downloads/)
2. **MongoDB** — Either:
   - [MongoDB Community Server](https://www.mongodb.com/try/download/community) (local)
   - [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) (cloud, free tier available)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Mats914/pythonChat.git
cd pythonChat
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
```

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **macOS/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root folder:

```
MONGO_URI=mongodb://localhost:27017/
```

- **Local MongoDB:** Use `mongodb://localhost:27017/`
- **MongoDB Atlas:** Use your connection string from the Atlas dashboard (e.g. `mongodb+srv://user:password@cluster.mongodb.net/`)

> ⚠️ Never commit the `.env` file — it is listed in `.gitignore` to protect your credentials.

### 5. Run the application

```bash
python app.py
```

Make sure MongoDB is running before you start the app. A chat window will open where you can type messages and see them appear in real-time.

## Project Structure

```
pythonChat/
├── app.py           # Main application (GUI + MongoDB logic)
├── requirements.txt # Python dependencies
├── .env             # MongoDB URI (create this yourself)
├── .gitignore       # Ignores .env and other files
└── README.md        # This file
```

## Usage

1. **Enter your username** in the field at the top (default: "User")
2. **Type a message** in the input box
3. **Click "Send"** or press Enter to send
4. Messages from all users appear in the chat area with timestamp and username
5. To chat with others, run the app on multiple machines connected to the same MongoDB instance

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "MONGO_URI not found in .env file" | Create a `.env` file in the project folder with `MONGO_URI=mongodb://localhost:27017/` |
| "Connection Failed" / "Could not connect to MongoDB" | Ensure MongoDB is running. For local install, start the MongoDB service. For Atlas, check your connection string and network access. |
| `ModuleNotFoundError` for pymongo or dotenv | Run `pip install -r requirements.txt` |

## License

This project is open source and available for educational and portfolio use.

---

**Author:** Mats914  
**Repository:** [github.com/Mats914/pythonChat](https://github.com/Mats914/pythonChat)
