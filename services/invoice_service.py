from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
import os
import webbrowser
import uuid

GST_PERCENT = 18
SHOP_NAME = "SHOPPING MART"
SHOP_LOGO = "logo.png"

def generate_invoice(customer_name, items):
    bill_no = uuid.uuid4().hex[:8].upper()
    filename = f"invoice_{bill_no}.pdf"
    filepath = os.path.join(os.getcwd(), filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4
    y = height - 50

    if os.path.exists(SHOP_LOGO):
        c.drawImage(SHOP_LOGO, 50, y - 40, width=60, height=60)
        y -= 70

    c.setFont("Helvetica-Bold", 18)
    c.drawString(130, y, SHOP_NAME)
    y -= 25

    c.setFont("Helvetica", 10)
    c.drawString(50, y, f"Bill No: {bill_no}")
    y -= 15
    c.drawString(50, y, f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}")
    y -= 15
    c.drawString(50, y, f"Customer: {customer_name}")
    y -= 30

    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, y, "Product")
    c.drawString(260, y, "Qty")
    c.drawString(310, y, "Price")
    c.drawString(380, y, "Total")
    y -= 15
    c.line(50, y, 500, y)
    y -= 15

    subtotal = 0
    c.setFont("Helvetica", 10)

    for name, qty, price in items:
        line_total = qty * price
        subtotal += line_total
        c.drawString(50, y, name)
        c.drawString(260, y, str(qty))
        c.drawString(310, y, f"{price:.2f}")
        c.drawString(380, y, f"{line_total:.2f}")
        y -= 18

    y -= 10
    c.line(50, y, 500, y)
    y -= 20

    gst_amount = subtotal * GST_PERCENT / 100
    grand_total = subtotal + gst_amount

    c.setFont("Helvetica-Bold", 11)
    c.drawString(300, y, "Subtotal:")
    c.drawString(420, y, f"{subtotal:.2f}")
    y -= 15

    c.drawString(300, y, f"GST ({GST_PERCENT}%):")
    c.drawString(420, y, f"{gst_amount:.2f}")
    y -= 20

    c.setFont("Helvetica-Bold", 13)
    c.drawString(300, y, "Grand Total:")
    c.drawString(420, y, f"₹ {grand_total:.2f}")

    c.save()
    webbrowser.open(filepath)
    return filepath
