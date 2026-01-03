from tkinter import *
from datetime import datetime

class EthicalKeyLogger:
    def __init__(self, root):
        self.root = root
        self.root.title("Educational Key Logger (Ethical)")
        self.root.geometry("520x360")
        self.root.resizable(False, False)

        self.log_file = "keylog.txt"
        self.build_ui()

    def build_ui(self):
        Label(
            self.root,
            text="⚠ EDUCATIONAL KEY LOGGER\nLogs ONLY inside this box\nUser Consent Required",
            fg="red",
            font=("Arial", 10, "bold")
        ).pack(pady=10)

        self.text = Text(self.root, width=60, height=12)
        self.text.pack()
        self.text.bind("<KeyPress>", self.log_key)

        Button(
            self.root,
            text="Clear Log File",
            command=self.clear_log
        ).pack(pady=10)

        Label(
            self.root,
            text="Logs saved in keylog.txt",
            fg="gray"
        ).pack()

    def log_key(self, event):
        timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")

        # Handle printable characters
        if event.char and event.char.isprintable():
            log_entry = f"{timestamp} {event.char}\n"

        # Handle special keys
        else:
            log_entry = f"{timestamp} <{event.keysym}>\n"

        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)

    def clear_log(self):
        with open(self.log_file, "w", encoding="utf-8") as f:
            f.write("")
        self.text.delete("1.0", END)

root = Tk()
EthicalKeyLogger(root)
root.mainloop()
