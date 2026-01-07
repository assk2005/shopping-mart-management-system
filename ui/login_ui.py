import tkinter as tk
from tkinter import messagebox
from services.auth_service import authenticate

BG_COLOR = "#1e1e2f"
CARD_COLOR = "#2a2a40"
BTN_COLOR = "#4e73df"
TEXT_COLOR = "#ffffff"
ENTRY_BG = "#3a3a55"

def open_login(root, on_success):
    win = tk.Toplevel(root)
    win.title("Login")
    win.state("zoomed")
    win.configure(bg=BG_COLOR)

    container = tk.Frame(win, bg=BG_COLOR)
    container.pack(fill="both", expand=True)

    card = tk.Frame(container, bg=CARD_COLOR, padx=50, pady=40)
    card.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        card,
        text="Shopping Mart Login",
        font=("Segoe UI", 22, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack(pady=(0, 30))

    tk.Label(card, text="Username", bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w")
    username = tk.Entry(
        card,
        bg=ENTRY_BG,
        fg=TEXT_COLOR,
        insertbackground=TEXT_COLOR,
        relief="flat",
        width=28,
        font=("Segoe UI", 12)
    )
    username.pack(pady=(5, 20))

    tk.Label(card, text="Password", bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w")
    password = tk.Entry(
        card,
        show="*",
        bg=ENTRY_BG,
        fg=TEXT_COLOR,
        insertbackground=TEXT_COLOR,
        relief="flat",
        width=28,
        font=("Segoe UI", 12)
    )
    password.pack(pady=(5, 30))

    def login():
        user = authenticate(username.get(), password.get())
        if user:
            win.destroy()
            on_success(user)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    login_btn = tk.Button(
        card,
        text="Login",
        command=login,
        bg=BTN_COLOR,
        fg="white",
        font=("Segoe UI", 13),
        relief="flat",
        width=20,
        pady=10,
        activebackground="#2e59d9",
        activeforeground="white"
    )
    login_btn.pack()

    username.bind("<Return>", lambda e: password.focus())
    password.bind("<Return>", lambda e: login_btn.invoke())

    username.focus()
