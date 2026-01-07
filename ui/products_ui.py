import tkinter as tk
from tkinter import ttk
from services.product_service import add_product, get_all_products

BG_COLOR = "#1e1e2f"
HEADER_COLOR = "#151526"
CARD_COLOR = "#2a2a40"
BTN_COLOR = "#4e73df"
TEXT_COLOR = "#ffffff"
ENTRY_BG = "#3a3a55"

def open_product_window():
    win = tk.Toplevel()
    win.title("Product Management")
    win.state("zoomed")
    win.configure(bg=BG_COLOR)

    header = tk.Frame(win, bg=HEADER_COLOR, height=60)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Manage Products",
        font=("Segoe UI", 20, "bold"),
        bg=HEADER_COLOR,
        fg=TEXT_COLOR
    ).pack(side="left", padx=30, pady=10)

    content = tk.Frame(win, bg=BG_COLOR)
    content.pack(fill="both", expand=True, padx=30, pady=20)

    form_card = tk.Frame(content, bg=CARD_COLOR, padx=25, pady=25)
    form_card.pack(side="left", fill="y", padx=(0, 20))

    tk.Label(form_card, text="Add New Product",
             font=("Segoe UI", 16, "bold"),
             bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w", pady=(0, 20))

    def field(label):
        tk.Label(form_card, text=label, bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="w")
        e = tk.Entry(form_card, bg=ENTRY_BG, fg=TEXT_COLOR,
                     insertbackground=TEXT_COLOR, relief="flat", width=30)
        e.pack(pady=(5, 15))
        return e

    name = field("Product Name")
    category = field("Category")
    price = field("Price")
    quantity = field("Quantity")

    def save():
        add_product(name.get(), category.get(), float(price.get()), int(quantity.get()))
        load_products()

    tk.Button(
        form_card,
        text="Add Product",
        command=save,
        bg=BTN_COLOR,
        fg="white",
        font=("Segoe UI", 12),
        relief="flat",
        width=25,
        pady=10
    ).pack(pady=10)

    table_card = tk.Frame(content, bg=CARD_COLOR, padx=20, pady=20)
    table_card.pack(side="right", fill="both", expand=True)

    tk.Label(
        table_card,
        text="Product Inventory",
        font=("Segoe UI", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", pady=(0, 15))

    columns = ("ID", "Name", "Category", "Price", "Stock")
    table = ttk.Treeview(table_card, columns=columns, show="headings", height=18)

    for col in columns:
        table.heading(col, text=col)
        table.column(col, anchor="center")

    table.pack(fill="both", expand=True)

    def load_products():
        table.delete(*table.get_children())
        for p in get_all_products():
            table.insert("", tk.END, values=p)

    load_products()
