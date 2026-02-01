import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import pymongo
import os
from datetime import datetime
from dotenv import load_dotenv

# Constants
MAX_MESSAGE_LENGTH = 500
REFRESH_INTERVAL_MS = 1000

# Load environment variables from .env
load_dotenv()
mongo_uri = os.getenv("MONGO_URI")

if not mongo_uri:
    messagebox.showerror("Settings Error", "MONGO_URI not found in .env file")
    exit(1)

# Connect to MongoDB with error handling
try:
    client = pymongo.MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    db = client["pythonChat"]
    messages_collection = db["messages"]
except pymongo.errors.ServerSelectionTimeoutError:
    messagebox.showerror(
        "Connection Failed",
        "Could not connect to MongoDB. Make sure MongoDB is running and the URI is correct.\n"
        f"URI used: {mongo_uri}"
    )
    exit(1)
except Exception as e:
    messagebox.showerror("Connection Error", f"Error connecting to MongoDB:\n{str(e)}")
    exit(1)

# Create the GUI window
root = tk.Tk()
root.title("Python Chat")
root.geometry("550x550")
root.minsize(400, 400)

# Username frame
username_frame = tk.Frame(root)
username_frame.pack(pady=(10, 5), fill="x", padx=10)
tk.Label(username_frame, text="Username:").pack(side="left", padx=(0, 5))
username_entry = tk.Entry(username_frame, width=20)
username_entry.pack(side="left")
username_entry.insert(0, "User")

# Message input frame
input_frame = tk.Frame(root)
input_frame.pack(pady=10, fill="x", padx=10)
message_entry = tk.Entry(input_frame, width=45)
message_entry.pack(side="left", padx=(0, 5))

def send_message():
    text = message_entry.get().strip()
    username = username_entry.get().strip() or "Anonymous"

    if not text:
        messagebox.showwarning("Warning", "Please enter a message")
        return

    if len(text) > MAX_MESSAGE_LENGTH:
        messagebox.showwarning(
            "Message too long",
            f"Maximum message length is {MAX_MESSAGE_LENGTH} characters"
        )
        return

    try:
        messages_collection.insert_one({
            "text": text,
            "username": username,
            "timestamp": datetime.now().isoformat()
        })
        message_entry.delete(0, tk.END)
    except pymongo.errors.ServerSelectionTimeoutError:
        messagebox.showerror("Send Failed", "Could not connect to MongoDB. Check connection and try again.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to send message:\n{str(e)}")

send_button = tk.Button(input_frame, text="Send", command=send_message)
send_button.pack(side="left")

# Messages display with scrollbar
messages_frame = tk.Frame(root)
messages_frame.pack(pady=10, fill="both", expand=True, padx=10)
tk.Label(messages_frame, text="Messages:", font=("", 10, "bold")).pack(anchor="w")

messages_container = tk.Frame(messages_frame)
messages_container.pack(fill="both", expand=True)

messages_text = ScrolledText(
    messages_container,
    wrap=tk.WORD,
    state="disabled",
    font=("Segoe UI", 10),
    height=15
)
messages_text.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(messages_container, command=messages_text.yview)
scrollbar.pack(side="right", fill="y")
messages_text.config(yscrollcommand=scrollbar.set)

def fetch_messages():
    try:
        messages = list(messages_collection.find().sort("_id"))
        messages_text.config(state="normal")
        messages_text.delete(1.0, tk.END)
        messages_text.insert(tk.END, "Messages:\n\n")

        for m in messages:
            text = m.get("text", "")
            username = m.get("username", "Anonymous")
            ts = m.get("timestamp", "")
            try:
                dt = datetime.fromisoformat(ts)
                time_str = dt.strftime("%Y-%m-%d %H:%M")
            except (ValueError, TypeError):
                time_str = ts if ts else "-"
            messages_text.insert(tk.END, f"[{time_str}] {username}: {text}\n")

        messages_text.config(state="disabled")
        messages_text.see(tk.END)
    except pymongo.errors.ServerSelectionTimeoutError:
        pass  # Silently skip refresh if connection lost; user can retry send
    except Exception:
        pass
    finally:
        root.after(REFRESH_INTERVAL_MS, fetch_messages)

# Start fetching messages
fetch_messages()

# Run the application
root.mainloop()
