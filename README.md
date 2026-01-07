# Shopping Mart Management System

A full-featured desktop-based Shopping Mart Management System developed using Python, Tkinter, and MySQL.  
The application simulates a real-world retail POS system with inventory management, billing, reporting, and printable invoices.

---

## Features

- User authentication (Login system)
- Product and inventory management
- Customer management
- POS-style billing system
- Live cart and stock validation
- GST calculation
- Printable PDF invoice with shop logo and bill number
- Auto-open invoice after billing
- Sales reports and analytics (daily, monthly, best-selling products)
- Modern full-screen desktop UI

---

## Tech Stack

- Python
- Tkinter (GUI)
- MySQL (Database)
- ReportLab (PDF invoice generation)

---

## Project Structure

```
shopping-mart-management/
│
├── ui/
│ ├── login_ui.py
│ ├── products_ui.py
│ ├── customers_ui.py
│ ├── billing_ui.py
│ └── reports_ui.py
│
├── services/
│ ├── auth_service.py
│ ├── product_service.py
│ ├── customer_service.py
│ ├── billing_service.py
│ └── invoice_service.py
│
├── database/
│ └── db_connection.py
│
├── database.sql
├── logo.png
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/shopping-mart-management.git
