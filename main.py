import tkinter as tk
from tkinter import ttk
from ui.products_ui import open_product_window
from ui.billing_ui import open_billing_window
from ui.customers_ui import open_customer_window
from ui.reports_ui import open_reports_window
from ui.login_ui import open_login

BG_COLOR = "#1e1e2f"
CARD_COLOR = "#2a2a40"
BTN_COLOR = "#4e73df"
TEXT_COLOR = "#ffffff"

root = tk.Tk()
root.title("Shopping Mart Management System")
root.state("zoomed")
root.configure(bg=BG_COLOR)

style = ttk.Style(root)
style.theme_use("default")
style.configure("Treeview", rowheight=26)
style.configure("TButton", padding=8)

def clear_root():
    for widget in root.winfo_children():
        widget.destroy()

def show_dashboard(user):
    clear_root()

    container = tk.Frame(root, bg=BG_COLOR)
    container.pack(fill="both", expand=True)

    title = tk.Label(
        container,
        text="Shopping Mart Management System",
        font=("Segoe UI", 26, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )
    title.pack(pady=30)

    card = tk.Frame(container, bg=CARD_COLOR, padx=50, pady=40)
    card.pack()

    def dash_button(text, command):
        return tk.Button(
            card,
            text=text,
            command=command,
            font=("Segoe UI", 14),
            width=22,
            bg=BTN_COLOR,
            fg="white",
            activebackground="#2e59d9",
            relief="flat",
            pady=12
        )

    dash_button("Manage Products", open_product_window).pack(pady=10)
    dash_button("Customers", open_customer_window).pack(pady=10)
    dash_button("Billing", open_billing_window).pack(pady=10)
    dash_button("Reports", open_reports_window).pack(pady=10)

def start_app():
    open_login(root, show_dashboard)

start_app()
root.mainloop()