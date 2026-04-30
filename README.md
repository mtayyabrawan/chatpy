# Chatpy – Python CLI Chat Application

A simple terminal based chat application built with Python. Supports multiple users, chatrooms, and messaging using a menu driven interface.

---

## 🚀 Features

* Multi-user system (create & switch users)
* Chatroom creation & management
* Send and view messages
* Chat history tracking
* Unique IDs for users, rooms, and messages
* Clean CLI interface

---

## 🧠 Tech Stack

* Python 3.10+
* Object-Oriented Programming (OOP)
* Standard Library only (no dependencies)

---

## 📦 Installation

```bash
git clone https://github.com/yourusername/chatpy.git
cd chatpy
python main.py
```

---

## 🎮 Usage

Run the app:

```bash
python main.py
```

Menu options include:

1. Create user
2. Create chatroom
3. List chatrooms
4. List users
5. Switch user
6. Join chatroom
7. Leave chatroom
8. Send message
9. View chat history
10. Exit

---

## 📁 Project Structure

```tree
chatpy/
├── main.py        # App logic & menu
├── classes.py     # User, Message, ChatRoom
├── utils.py       # Helper functions
└── README.md
```

---

## ⚙️ Core Concepts

* **User** → unique ID + username
* **ChatRoom** → manages users + messages
* **Message** → content + sender + timestamp

---

## ❗ Common Issues

* Must create a user before chatting
* Must join a chatroom before sending messages
* IDs must be numeric

---

## 🔮 Future Improvements

* Database (SQLite)
* GUI (Tkinter / Web)
* Networking (real-time chat)
* Authentication system

---

## 🤝 Contributing

Pull requests welcome. Keep it clean, simple, and readable.
