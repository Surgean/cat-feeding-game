
import random
import tkinter as tk
from tkinter import scrolledtext
import sqlite3

DB_NAME = "cat_feed.db"

# List of cats
cats = ["Whiskers", "Mittens", "Shadow", "Tiger", "Luna"]
cat_hunger = {cat: 0 for cat in cats}

# Initialize main window
root = tk.Tk()
root.title("Cat Feeding Game")

# Scrollable text area
log = scrolledtext.ScrolledText(root, width=50, height=20, state='disabled', wrap='word')
log.pack(padx=10, pady=10)

# Label to show current cat
current_cat_label = tk.Label(root, text="", font=("Arial", 14))
current_cat_label.pack(pady=5)

# Status label
status_label = tk.Label(root, text="", font=("Arial", 12))
status_label.pack(pady=5)

# Function to update log
def add_log(message):
    log.config(state='normal')
    log.insert(tk.END, message + "\n")
    log.yview(tk.END)
    log.config(state='disabled')

# Function to update cat status
def update_status():
    status_text = "Cat Status:\n"
    for cat, fullness in cat_hunger.items():
        status_text += f"{cat}: {'🥛' * fullness} ({fullness}/5)\n"
    status_label.config(text=status_text)

# Pick a random cat
def next_cat():
    global current_cat
    available_cats = [cat for cat in cats if cat_hunger[cat] < 5]
    if not available_cats:
        add_log("Congratulations! All the cats are full! 🎉😸")
        current_cat_label.config(text="")
        return
    current_cat = random.choice(available_cats)
    current_cat_label.config(text=f"A cat named {current_cat} is here and wants milk!")

# Database helper functions
def update_feed_db(cat):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT feed_count FROM feeds WHERE cat_name = ?", (cat,))
    result = cursor.fetchone()
    if result:
        new_count = result[0] + 1
        cursor.execute("UPDATE feeds SET feed_count = ? WHERE cat_name = ?", (new_count, cat))
    else:
        cursor.execute("INSERT INTO feeds (cat_name, feed_count) VALUES (?, ?)", (cat, 1))
    conn.commit()
    conn.close()

def show_leaderboard():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT cat_name, feed_count FROM feeds ORDER BY feed_count DESC")
    leaderboard = cursor.fetchall()
    conn.close()
    
    add_log("\n🏆 Feed Leaderboard 🏆")
    for i, (cat, count) in enumerate(leaderboard, start=1):
        add_log(f"{i}. {cat}: {count} feeds")
    add_log("")

# Feed or skip functions
def feed_cat():
    cat_hunger[current_cat] += 1
    add_log(f"You fed {current_cat} some milk! 🥛")
    update_status()
    update_feed_db(current_cat)
    next_cat()

def skip_cat():
    add_log(f"{current_cat} is sad 😿")
    update_status()
    next_cat()

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

feed_button = tk.Button(button_frame, text="Feed", width=10, command=feed_cat)
feed_button.pack(side='left', padx=5)

skip_button = tk.Button(button_frame, text="Skip", width=10, command=skip_cat)
skip_button.pack(side='left', padx=5)

leaderboard_button = tk.Button(button_frame, text="Leaderboard", width=10, command=show_leaderboard)
leaderboard_button.pack(side='left', padx=5)

quit_button = tk.Button(button_frame, text="Quit", width=10, command=root.destroy)
quit_button.pack(side='left', padx=5)

# Start the game
add_log("Welcome to the Cat Feeding Game!")
add_log("Your goal is to feed milk to the cats until they are full.\n")
update_status()
next_cat()

root.mainloop()
