import random
import tkinter as tk
from tkinter import scrolledtext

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

# Function to update log
def add_log(message):
    log.config(state='normal')
    log.insert(tk.END, message + "\n")
    log.yview(tk.END)  # auto-scroll
    log.config(state='disabled')

# Function to update cat status
status_label = tk.Label(root, text="", font=("Arial", 12))
status_label.pack(pady=5)

def update_status():
    status_text = "Cat Status:\n"
    for cat, fullness in cat_hunger.items():
        status_text += f"{cat}: {'🥛' * fullness} ({fullness}/5)\n"
    status_label.config(text=status_text)

# Function to pick a random cat
def next_cat():
    global current_cat
    available_cats = [cat for cat in cats if cat_hunger[cat] < 5]
    if not available_cats:
        add_log("Congratulations! All the cats are full! 🎉😸")
        current_cat_label.config(text="")
        return
    current_cat = random.choice(available_cats)
    current_cat_label.config(text=f"A cat named {current_cat} is here and wants milk!")

# Feed or skip functions
def feed_cat():
    cat_hunger[current_cat] += 1
    add_log(f"You fed {current_cat} some milk! 🥛")
    update_status()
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

quit_button = tk.Button(button_frame, text="Quit", width=10, command=root.destroy)
quit_button.pack(side='left', padx=5)

# Start the game
add_log("Welcome to the Cat Feeding Game!")
add_log("Your goal is to feed milk to the cats until they are full.\n")
update_status()
next_cat()

root.mainloop()
