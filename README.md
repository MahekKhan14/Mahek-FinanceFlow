# FinanceFlow – A Personal Finance Diary
Built and designed as a personal project by Mahek.

FinanceFlow is a desktop application built using Python that helps track daily expenses in a simple, calm, and diary-like way.

Instead of feeling like a finance tool full of numbers and dashboards, FinanceFlow is designed to feel personal — like writing down where your money went and reflecting on it over time.

This project started as a small terminal-based tracker and gradually evolved into a complete desktop application with a graphical interface and a standalone executable.

# Why I built this?

Most beginner finance applications are either too complex or too rigid.  
I wanted to build something that feels approachable, personal, and easy to use — even for someone who is not technical.

The goal was not just to track expenses, but to make users feel comfortable opening the app every day.

# What this application does ?

FinanceFlow allows a single user to:

• Add daily expense entries  
• View all transactions in one place  
• Filter entries by week or by month  
• See monthly spending summaries  
• Visualize spending trends using graphs  
• Delete entries safely with confirmation  

The application starts with a clean state — no preloaded data — so users have full ownership of their diary.

# Technology used and why?

Python  
Chosen for its simplicity, readability, and fast development.

Tkinter  
Used to build a native desktop interface without external UI frameworks.

Pandas  
Handles reading, filtering, and aggregating transaction data efficiently.

Matplotlib  
Used to visualize spending trends over time.

CSV file  
Acts as lightweight local storage. It is simple, portable, and ideal for a single-user offline application.

PyInstaller  
Used to package the app into a Windows executable so users don’t need the terminal or Python installed.

# Design and development decisions-

• The app is intentionally single-user to keep it personal and simple  
• No database was used to avoid unnecessary complexity  
• Deleting data always requires confirmation to prevent mistakes  
• The interface uses soft colors to feel calm and non-intimidating  
• Data persists locally so the app works fully offline  

# How to run the project locally?

1. Clone the repository  
2. Install dependencies  

```bash
pip install -r requirements.txt

# To Run write: 
python gui_app.py

# The project can be packaged into a standalone Windows executable using PyInstaller.
pyinstaller --onefile --windowed gui_app.py
