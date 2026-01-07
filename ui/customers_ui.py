import tkinter as tk
from tkinter import ttk
from services.customer_service import add_customer, get_customers

BG_COLOR = "#1e1e2f"
HEADER_COLOR = "#151526"
CARD_COLOR = "#2a2a40"
BTN_COLOR = "#4e73df"
TEXT_COLOR = "#ffffff"
ENTRY_BG = "#3a3a55"

def open_customer_window():
    win = tk.Toplevel()
    win.title("Customer Management")
    win.state("zoomed")
    win.configure(bg=BG_COLOR)

    header = tk.Frame(win, bg=HEADER_COLOR, height=60)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Manage Customers",
        font=("Segoe UI", 20, "bold"),
        bg=HEADER_COLOR,
        fg=TEXT_COLOR
    ).pack(side="left", padx=30, pady=10)

    content = tk.Frame(win, bg=BG_COLOR)
    content.pack(fill="both", expand=True, padx=30, pady=20)

    form_card = tk.Frame(content, bg=CARD_COLOR, padx=25, pady=25)
    form_card.pack(side="left", fill="y", padx=(0, 20))

    tk.Label(
        form_card,
        text="Add New Customer",
        font=("Segoe UI", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", pady=(0, 20))

    tk.Label(form_card, text="Customer Name",
             bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w")
    name = tk.Entry(form_card, bg=ENTRY_BG, fg=TEXT_COLOR,
                    insertbackground=TEXT_COLOR, relief="flat", width=30)
    name.pack(pady=(5, 20))

    tk.Label(form_card, text="Mobile Number",
             bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w")
    mobile = tk.Entry(form_card, bg=ENTRY_BG, fg=TEXT_COLOR,
                      insertbackground=TEXT_COLOR, relief="flat", width=30)
    mobile.pack(pady=(5, 25))

    def save():
        add_customer(name.get(), mobile.get())
        load_customers()

    tk.Button(
        form_card,
        text="Add Customer",
        command=save,
        bg=BTN_COLOR,
        fg="white",
        font=("Segoe UI", 12),
        relief="flat",
        width=25,
        pady=10
    ).pack()

    table_card = tk.Frame(content, bg=CARD_COLOR, padx=20, pady=20)
    table_card.pack(side="right", fill="both", expand=True)

    tk.Label(
        table_card,
        text="Customer List",
        font=("Segoe UI", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", pady=(0, 15))

    table = ttk.Treeview(
        table_card,
        columns=("ID", "Name", "Mobile"),
        show="headings",
        height=18
    )

    for col in ("ID", "Name", "Mobile"):
        table.heading(col, text=col)
        table.column(col, anchor="center")

    table.pack(fill="both", expand=True)

    def load_customers():
        table.delete(*table.get_children())
        for c in get_customers():
            table.insert("", tk.END, values=c)

    load_customers()
