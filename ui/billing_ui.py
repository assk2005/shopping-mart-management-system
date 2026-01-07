import tkinter as tk
from tkinter import ttk, messagebox
from services.product_service import get_products_for_billing
from services.customer_service import get_customers
from services.billing_service import create_sale
from services.invoice_service import generate_invoice

BG_COLOR = "#1e1e2f"
HEADER_COLOR = "#151526"
CARD_COLOR = "#2a2a40"
BTN_COLOR = "#4e73df"
TEXT_COLOR = "#ffffff"
ENTRY_BG = "#3a3a55"

def open_billing_window():
    win = tk.Toplevel()
    win.title("Billing / POS")
    win.state("zoomed")
    win.configure(bg=BG_COLOR)

    header = tk.Frame(win, bg=HEADER_COLOR, height=60)
    header.pack(fill="x")

    tk.Label(header, text="Billing / Point of Sale",
             font=("Segoe UI", 20, "bold"),
             bg=HEADER_COLOR, fg=TEXT_COLOR).pack(side="left", padx=30)

    content = tk.Frame(win, bg=BG_COLOR)
    content.pack(fill="both", expand=True, padx=30, pady=20)

    left = tk.Frame(content, bg=BG_COLOR)
    left.pack(side="left", fill="y", padx=(0, 20))

    right = tk.Frame(content, bg=CARD_COLOR, padx=20, pady=20)
    right.pack(side="right", fill="both", expand=True)

    customers = get_customers()
    if not customers:
        messagebox.showerror("Error", "No customers found")
        win.destroy()
        return

    customer_map = {f"{c[1]} (ID:{c[0]})": c[0] for c in customers}
    cust_var = tk.StringVar(value=list(customer_map.keys())[0])

    tk.Label(left, text="Customer", bg=BG_COLOR, fg=TEXT_COLOR,
             font=("Segoe UI", 14, "bold")).pack(anchor="w")
    tk.OptionMenu(left, cust_var, *customer_map.keys()).pack(fill="x", pady=10)

    products = get_products_for_billing()
    if not products:
        messagebox.showerror("Error", "No products in stock")
        win.destroy()
        return

    product_map = {f"{p[1]} | ₹{p[2]} | Stock:{p[3]}": p for p in products}
    product_name_by_id = {p[0]: p[1] for p in products}

    prod_var = tk.StringVar(value=list(product_map.keys())[0])

    tk.Label(left, text="Product", bg=BG_COLOR, fg=TEXT_COLOR,
             font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(20, 0))
    tk.OptionMenu(left, prod_var, *product_map.keys()).pack(fill="x", pady=10)

    tk.Label(left, text="Quantity", bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w")
    qty_entry = tk.Entry(left, bg=ENTRY_BG, fg=TEXT_COLOR,
                         insertbackground=TEXT_COLOR, relief="flat")
    qty_entry.pack(fill="x", pady=10)

    columns = ("Product", "Qty", "Price", "Total")
    table = ttk.Treeview(right, columns=columns, show="headings", height=15)
    for col in columns:
        table.heading(col, text=col)
        table.column(col, anchor="center")
    table.pack(fill="both", expand=True)

    total_var = tk.StringVar(value="Total: ₹ 0.00")
    tk.Label(right, textvariable=total_var,
             font=("Segoe UI", 18, "bold"),
             bg=CARD_COLOR, fg=TEXT_COLOR).pack(anchor="e", pady=15)

    cart = []

    def update_total():
        total = sum(q * p for _, q, p in cart)
        total_var.set(f"Total: ₹ {total:.2f}")
        return total

    def add_to_cart():
        if not qty_entry.get().isdigit():
            messagebox.showerror("Error", "Enter valid quantity")
            return
        product = product_map[prod_var.get()]
        qty = int(qty_entry.get())
        if qty <= 0 or qty > product[3]:
            messagebox.showerror("Error", "Invalid quantity")
            return
        cart.append((product[0], qty, product[2]))
        table.insert("", tk.END,
                     values=(product[1], qty, product[2], qty * product[2]))
        update_total()
        qty_entry.delete(0, tk.END)

    def checkout():
        if not cart:
            messagebox.showerror("Error", "Cart is empty")
            return
        customer_display = cust_var.get()
        customer_id = customer_map[customer_display]
        customer_name = customer_display.split(" (")[0]
        create_sale(customer_id, cart)
        bill_items = []
        for pid, qty, price in cart:
            bill_items.append((product_name_by_id[pid], qty, price))
        generate_invoice(customer_name, bill_items)
        win.destroy()

    tk.Button(left, text="Add to Cart",
              command=add_to_cart,
              bg=BTN_COLOR, fg="white",
              font=("Segoe UI", 12),
              relief="flat", pady=10).pack(fill="x", pady=(10, 30))

    tk.Button(right, text="Checkout",
              command=checkout,
              bg=BTN_COLOR, fg="white",
              font=("Segoe UI", 14),
              relief="flat", pady=12).pack(anchor="e", pady=10)
