import tkinter as tk
from tkinter import scrolledtext
import re

# --- Library Database ---
LIBRARY_DB = [
    (
        ["game", "snake", "sprite", "2d", "arcade", "animation", "graphics", "joystick"],
        "pygame",
        "The go-to library for making 2D games in Python. Handles windows, graphics, sound, keyboard/mouse input, sprites, and game loops.",
        "pip install pygame",
        "https://www.pygame.org/docs/"
    ),
    (
        ["scrape", "crawl", "website", "html", "parse", "extract", "web data"],
        "beautifulsoup4",
        "The most popular HTML parser for web scraping. Pair it with requests to fetch pages and extract exactly the data you need.",
        "pip install beautifulsoup4 requests",
        "https://www.crummy.com/software/BeautifulSoup/bs4/doc/"
    ),
    (
        ["api", "rest", "endpoint", "route", "server", "backend", "web server"],
        "fastapi",
        "The fastest and most modern way to build REST APIs in Python. Auto-generates docs and validates data.",
        "pip install fastapi uvicorn",
        "https://fastapi.tiangolo.com/"
    ),
    (
        ["flask", "website", "web app", "webpage", "html template", "simple server"],
        "flask",
        "A lightweight web framework perfect for small websites and web apps. Easy to learn and very flexible.",
        "pip install flask",
        "https://flask.palletsprojects.com/"
    ),
    (
        ["excel", "xlsx", "spreadsheet", "xls", "workbook", "sheet"],
        "openpyxl",
        "Read and write Excel .xlsx files with full control over cells, formatting, charts, and formulas.",
        "pip install openpyxl",
        "https://openpyxl.readthedocs.io/"
    ),
    (
        ["data", "csv", "dataframe", "pandas", "analysis", "table", "statistics", "filter", "sort"],
        "pandas",
        "The essential data analysis library. Load CSVs, filter rows, compute statistics, and export results.",
        "pip install pandas",
        "https://pandas.pydata.org/docs/"
    ),
    (
        ["machine learning", "ml", "classify", "regression", "predict", "train model", "random forest"],
        "scikit-learn",
        "The most popular ML library. Includes classification, regression, clustering, and model evaluation.",
        "pip install scikit-learn",
        "https://scikit-learn.org/stable/"
    ),
    (
        ["gui", "desktop app", "window", "button", "interface", "form", "dialog", "widget"],
        "customtkinter",
        "A modern good-looking GUI library built on tkinter. Native-feeling buttons, sliders, and dark mode.",
        "pip install customtkinter",
        "https://customtkinter.tomschimansky.com/"
    ),
    (
        ["pdf", "read pdf", "extract pdf", "parse pdf"],
        "pypdf",
        "Read, merge, split, and extract text from PDF files. Lightweight and pure Python.",
        "pip install pypdf",
        "https://pypdf.readthedocs.io/"
    ),
    (
        ["email", "send email", "smtp", "gmail", "mail", "attachment"],
        "yagmail",
        "Send emails via Gmail in just 3 lines of code. Handles attachments and HTML content automatically.",
        "pip install yagmail",
        "https://github.com/kootenpv/yagmail"
    ),
    (
        ["image", "photo", "resize", "crop", "filter", "picture", "thumbnail", "png", "jpg"],
        "Pillow",
        "The standard Python image library. Open, resize, crop, rotate, filter, and save images in any format.",
        "pip install Pillow",
        "https://pillow.readthedocs.io/"
    ),
    (
        ["automate", "mouse", "keyboard", "click", "type", "macro", "hotkey", "robot"],
        "pyautogui",
        "Automate mouse movements, clicks, and keyboard input. Great for automating repetitive desktop tasks.",
        "pip install pyautogui",
        "https://pyautogui.readthedocs.io/"
    ),
    (
        ["plot", "chart", "graph", "visualize", "bar chart", "line graph", "histogram", "pie chart"],
        "matplotlib",
        "The standard Python plotting library. Create line charts, bar charts, scatter plots, and more.",
        "pip install matplotlib",
        "https://matplotlib.org/stable/contents.html"
    ),
    (
        ["discord", "bot", "discord bot", "slash command", "discord server"],
        "discord.py",
        "Build Discord bots in Python. Respond to messages, create slash commands, and manage servers.",
        "pip install discord.py",
        "https://discordpy.readthedocs.io/"
    ),
    (
        ["request", "http", "get", "post", "fetch", "api call", "json", "download"],
        "requests",
        "The simplest way to make HTTP requests in Python. GET, POST, headers, auth, JSON — all in one package.",
        "pip install requests",
        "https://docs.python-requests.org/"
    ),
    (
        ["qr", "qr code", "barcode", "generate qr"],
        "qrcode",
        "Generate QR codes as images in just a few lines. Supports custom colours and error correction levels.",
        "pip install qrcode[pil]",
        "https://github.com/lincolnloop/python-qrcode"
    ),
    (
        ["database", "sql", "sqlite", "query", "store data", "mysql", "postgres"],
        "sqlalchemy",
        "The most powerful Python database toolkit. Works with SQLite, PostgreSQL, MySQL and more.",
        "pip install sqlalchemy",
        "https://docs.sqlalchemy.org/"
    ),
    (
        ["schedule", "task", "cron", "repeat", "timer", "job", "interval", "daily"],
        "schedule",
        "Run Python functions on a schedule — every minute, hour, day, or at a specific time.",
        "pip install schedule",
        "https://schedule.readthedocs.io/"
    ),
]

def find_library(query):
    q = query.lower()
    words = re.findall(r"\w+", q)
    best, best_score = None, 0
    for entry in LIBRARY_DB:
        keywords = entry[0]
        score = sum(1 for kw in keywords if kw in q or any(kw in w for w in words))
        if score > best_score:
            best_score = score
            best = entry
    return best, best_score


# --- GUI ---
root = tk.Tk()
root.title("Python Library Finder")
root.geometry("700x540")
root.configure(bg="#1e1e2e")

# Title
tk.Label(root, text="🐍 Python Library Finder",
         font=("Segoe UI", 22, "bold"),
         bg="#1e1e2e", fg="#cdd6f4").pack(pady=(30, 5))

tk.Label(root, text="Describe what you want to build",
         font=("Segoe UI", 11),
         bg="#1e1e2e", fg="#6c7086").pack()

# Search bar row
search_frame = tk.Frame(root, bg="#1e1e2e")
search_frame.pack(pady=24, padx=40, fill="x")

query_var = tk.StringVar()
entry = tk.Entry(search_frame, textvariable=query_var,
                 font=("Segoe UI", 13),
                 bg="#2a2a3e", fg="#cdd6f4",
                 insertbackground="#cdd6f4",
                 relief="flat", bd=0,
                 highlightthickness=1,
                 highlightbackground="#45475a",
                 highlightcolor="#7c6af7")
entry.pack(side="left", fill="x", expand=True, ipady=10, padx=(0, 10))
entry.focus()

def on_search():
    query = query_var.get().strip()
    if not query:
        return

    match, score = find_library(query)

    # Clear the output box
    output.config(state="normal")
    output.delete("1.0", "end")

    if not match or score == 0:
        output.insert("end", "No match found. Try different keywords.\n\n")
        output.insert("end", "Examples: 'snake game', 'send email', 'read a PDF', 'plot a chart'")
    else:
        keywords, name, desc, install, docs = match
        output.insert("end", f"{name}\n", "library")
        output.insert("end", "\nDESCRIPTION\n", "label")
        output.insert("end", f"{desc}\n", "normal")
        output.insert("end", "\nINSTALL\n", "label")
        output.insert("end", f"  {install}\n", "install")
        output.insert("end", "\nDOCS\n", "label")
        output.insert("end", f"  {docs}\n", "muted")

    output.config(state="disabled")

entry.bind("<Return>", lambda e: on_search())

btn = tk.Button(search_frame, text="Search",
                font=("Segoe UI", 11, "bold"),
                bg="#7c6af7", fg="white",
                relief="flat", bd=0,
                padx=20, pady=8,
                cursor="hand2",
                command=on_search)
btn.pack(side="right")

# Output box
output = scrolledtext.ScrolledText(root,
    font=("Consolas", 11),
    bg="#2a2a3e", fg="#cdd6f4",
    relief="flat", bd=0,
    wrap="word", state="disabled",
    padx=14, pady=14,
    highlightthickness=1,
    highlightbackground="#45475a")
output.pack(fill="both", expand=True, padx=40, pady=(0, 30))

# Colour tags for the output
output.tag_config("library", foreground="#a6e3a1", font=("Segoe UI", 16, "bold"))
output.tag_config("label",   foreground="#7c6af7", font=("Segoe UI", 10, "bold"))
output.tag_config("install", foreground="#f9e2af", font=("Consolas", 11))
output.tag_config("muted",   foreground="#6c7086")
output.tag_config("normal",  foreground="#cdd6f4")

root.mainloop()