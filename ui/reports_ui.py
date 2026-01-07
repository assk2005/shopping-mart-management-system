import tkinter as tk
from tkinter import ttk
from services.report_service import daily_sales, monthly_sales, best_selling_products

BG_COLOR = "#1e1e2f"
HEADER_COLOR = "#151526"
CARD_COLOR = "#2a2a40"
BTN_COLOR = "#4e73df"
TEXT_COLOR = "#ffffff"

def open_reports_window():
    win = tk.Toplevel()
    win.title("Reports & Analytics")
    win.state("zoomed")
    win.configure(bg=BG_COLOR)

    # ===== Header =====
    header = tk.Frame(win, bg=HEADER_COLOR, height=60)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Reports & Analytics",
        font=("Segoe UI", 20, "bold"),
        bg=HEADER_COLOR,
        fg=TEXT_COLOR
    ).pack(side="left", padx=30, pady=10)

    # ===== Main Content =====
    content = tk.Frame(win, bg=BG_COLOR)
    content.pack(fill="both", expand=True, padx=30, pady=20)

    # ===== Left Panel (Report Options) =====
    left = tk.Frame(content, bg=CARD_COLOR, padx=20, pady=20)
    left.pack(side="left", fill="y", padx=(0, 20))

    tk.Label(
        left,
        text="Select Report",
        font=("Segoe UI", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", pady=(0, 20))

    # ===== Right Panel (Data Display) =====
    right = tk.Frame(content, bg=CARD_COLOR, padx=20, pady=20)
    right.pack(side="right", fill="both", expand=True)

    title_var = tk.StringVar(value="Report Data")

    tk.Label(
        right,
        textvariable=title_var,
        font=("Segoe UI", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", pady=(0, 15))

    table = ttk.Treeview(right, show="headings", height=18)
    table.pack(fill="both", expand=True)

    summary_var = tk.StringVar(value="")
    tk.Label(
        right,
        textvariable=summary_var,
        font=("Segoe UI", 14),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="e", pady=15)

    # ===== Helper Functions =====
    def clear_table(columns):
        table.delete(*table.get_children())
        table.config(columns=columns)
        for col in columns:
            table.heading(col, text=col)
            table.column(col, anchor="center")

    def show_daily_sales():
        data = daily_sales()
        title_var.set("Daily Sales Report")
        clear_table(("Date", "Total Sales"))
        total_sum = 0
        for d in data:
            table.insert("", tk.END, values=d)
            total_sum += d[1]
        summary_var.set(f"Total Revenue: ₹ {total_sum:.2f}")

    def show_monthly_sales():
        data = monthly_sales()
        title_var.set("Monthly Sales Report")
        clear_table(("Month", "Total Sales"))
        total_sum = 0
        for d in data:
            table.insert("", tk.END, values=d)
            total_sum += d[1]
        summary_var.set(f"Total Revenue: ₹ {total_sum:.2f}")

    def show_best_selling():
        data = best_selling_products()
        title_var.set("Best Selling Products")
        clear_table(("Product Name", "Quantity Sold"))
        for d in data:
            table.insert("", tk.END, values=d)
        summary_var.set(f"Top Product: {data[0][0]}" if data else "")

    # ===== Buttons =====
    def report_button(text, command):
        return tk.Button(
            left,
            text=text,
            command=command,
            bg=BTN_COLOR,
            fg="white",
            font=("Segoe UI", 12),
            relief="flat",
            pady=10,
            width=22
        )

    report_button("Daily Sales Report", show_daily_sales).pack(pady=8)
    report_button("Monthly Sales Report", show_monthly_sales).pack(pady=8)
    report_button("Best Selling Products", show_best_selling).pack(pady=8)