import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime


# Bot Responses
def get_bot_response(user_input):
    user_input = user_input.lower().strip()

    responses = {
        "hello": "Hi! Nice to meet you 😊",
        "hi": "Hello! How can I help you today?",
        "how are you": "I'm doing great. Thanks for asking!",
        "what is your name": "I'm CodeAlpha ChatBot 🤖",
        "who created you": "I was created using Python and Tkinter.",
        "help": "Try: hello, hi, date, time, thank you, bye",
        "thank you": "You're welcome! 😊",
        "thanks": "Happy to help!",
        "good morning": "Good morning! Have a productive day ☀️",
        "good afternoon": "Good afternoon! 😊",
        "good evening": "Good evening! 🌙",
        "date": f"Today's date is {datetime.now().strftime('%d-%m-%Y')}",
        "time": f"The current time is {datetime.now().strftime('%I:%M %p')}",
        "bye": "Goodbye! Have a wonderful day 👋"
    }

    return responses.get(
        user_input,
        "Sorry, I don't understand that. Type 'help' to see available commands."
    )


# Send Message
def send_message():
    user_message = entry_box.get().strip()

    if not user_message:
        return

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, f"\n👤 You: {user_message}\n", "user")

    response = get_bot_response(user_message)

    chat_area.insert(tk.END, f"🤖 Bot: {response}\n", "bot")

    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)

    entry_box.delete(0, tk.END)

    if user_message.lower() == "bye":
        root.after(2000, root.destroy)


# Clear Chat
def clear_chat():
    chat_area.config(state=tk.NORMAL)

    chat_area.delete(1.0, tk.END)

    chat_area.insert(
        tk.END,
        "🤖 Bot: Chat cleared successfully!\n\n",
        "bot"
    )

    chat_area.config(state=tk.DISABLED)


# Enter Key Support
def enter_pressed(event):
    send_message()


# Main Window
root = tk.Tk()

root.title("CodeAlpha Basic ChatBot")
root.geometry("900x750")
root.minsize(800, 650)
root.configure(bg="#1e1e1e")


# Header
header = tk.Label(
    root,
    text="🤖 CodeAlpha Basic ChatBot",
    bg="#121212",
    fg="white",
    font=("Segoe UI", 22, "bold"),
    pady=15
)
header.pack(fill=tk.X)


# Chat Area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    bg="#252526",
    fg="white",
    font=("Segoe UI", 12),
    padx=10,
    pady=10
)

chat_area.pack(
    padx=15,
    pady=15,
    fill=tk.BOTH,
    expand=True
)

chat_area.tag_config("user", foreground="#4FC3F7")
chat_area.tag_config("bot", foreground="#81C784")

chat_area.insert(
    tk.END,
    "🤖 Welcome to CodeAlpha Basic ChatBot!\n"
    "-------------------------------------------------\n\n"
    "Available Commands:\n\n"
    "• hello\n"
    "• hi\n"
    "• how are you\n"
    "• what is your name\n"
    "• good morning\n"
    "• good afternoon\n"
    "• good evening\n"
    "• date\n"
    "• time\n"
    "• thank you\n"
    "• help\n"
    "• bye\n\n"
    "Start chatting below!\n\n",
    "bot"
)

chat_area.config(state=tk.DISABLED)


# Bottom Frame
bottom_frame = tk.Frame(root, bg="#1e1e1e")
bottom_frame.pack(fill=tk.X, padx=15, pady=10)


# Input Box
entry_box = tk.Entry(
    bottom_frame,
    font=("Segoe UI", 12),
    bg="#2d2d30",
    fg="white",
    insertbackground="white"
)

entry_box.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    ipady=10,
    padx=(0, 10)
)

entry_box.bind("<Return>", enter_pressed)


# Clear Button
clear_button = tk.Button(
    bottom_frame,
    text="Clear",
    command=clear_chat,
    bg="#555555",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    padx=20,
    pady=8
)

clear_button.pack(side=tk.RIGHT, padx=(0, 10))


# Send Button
send_button = tk.Button(
    bottom_frame,
    text="Send",
    command=send_message,
    bg="#0078D7",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    padx=20,
    pady=8
)

send_button.pack(side=tk.RIGHT)


# Status Bar
status_bar = tk.Label(
    root,
    text="Status: Online",
    bg="#121212",
    fg="white",
    anchor="w",
    padx=10
)

status_bar.pack(side=tk.BOTTOM, fill=tk.X)


# Run App
root.mainloop()