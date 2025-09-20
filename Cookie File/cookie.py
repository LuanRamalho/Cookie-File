import tkinter as tk
import os
import json

# Arquivo local para armazenar se os cookies foram aceitos
COOKIE_FILE = "cookies.json"

def cookies_already_accepted():
    if os.path.exists(COOKIE_FILE):
        with open(COOKIE_FILE, "r") as f:
            data = json.load(f)
            return data.get("cookiesAccepted", False)
    return False

def accept_cookies():
    with open(COOKIE_FILE, "w") as f:
        json.dump({"cookiesAccepted": True}, f)
    banner_frame.destroy()

# Criar janela principal
root = tk.Tk()
root.title("Cookie Consent Popup")
root.geometry("600x400")
root.configure(bg="white")

# Se os cookies já foram aceitos, não mostra o banner
if not cookies_already_accepted():
    banner_frame = tk.Frame(root, bg="#222", bd=0, relief="solid")
    banner_frame.pack(side="bottom", fill="x", padx=20, pady=20)

    text_label = tk.Label(
        banner_frame,
        text="We use cookies to improve your experience. Accept to continue.",
        fg="white",
        bg="#222",
        font=("Arial", 12)
    )
    text_label.pack(side="left", padx=10)

    accept_button = tk.Button(
        banner_frame,
        text="Accept",
        bg="#27ae60",
        fg="white",
        activebackground="#2ecc71",
        activeforeground="white",
        relief="flat",
        padx=12,
        pady=6,
        command=accept_cookies
    )
    accept_button.pack(side="right", padx=10)

root.mainloop()
