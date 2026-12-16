
import tkinter as tk
from tkinter import ttk

# ฟังก์ชันคำนวณ
def calculate(*args):
    try:
        first_price = float(price_var.get())
        disc_pct = float(discount_var.get())

        disc = first_price * disc_pct / 100
        price = first_price - disc
        vat = price * 7 / 100
        total = price + vat

        result_discount.config(
            text=f"• ส่วนลด ({disc_pct:.0f}%): -{disc:.2f} บาท"
        )
        result_price.config(
            text=f"• ราคาหลังหักส่วนลด: {price:.2f} บาท"
        )
        result_vat.config(
            text=f"• ภาษีมูลค่าเพิ่ม (VAT 7%): +{vat:.2f} บาท"
        )
        result_total.config(
            text=f"• ราคาสุทธิที่ต้องจ่าย: {total:.2f} บาท"
        )

    except ValueError:
        result_discount.config(text="กรุณากรอกข้อมูลให้ถูกต้อง")
        result_price.config(text="")
        result_vat.config(text="")
        result_total.config(text="")


# หน้าต่างหลัก
root = tk.Tk()
root.title("แอปคำนวณส่วนลดและ VAT 7%")
root.geometry("700x620")
root.configure(bg="white")
root.resizable(False, False)

# ตัวแปร
price_var = tk.StringVar(value="1000")
discount_var = tk.StringVar(value="20")

price_var.trace_add("write", calculate)
discount_var.trace_add("write", calculate)

# หัวข้อ
title = tk.Label(
    root,
    text="แอปคำนวณส่วนลดและ VAT 7%",
    font=("Tahoma", 25, "bold"),
    bg="white",
    fg="#333333"
)
title.pack(pady=30)

# ราคาสินค้า
tk.Label(
    root,
    text="กรอกราคาเต็มของสินค้า (บาท):",
    font=("Tahoma", 11),
    bg="white"
).pack(anchor="w", padx=30)

price_entry = ttk.Spinbox(
    root,
    from_=0,
    to=1000000,
    increment=10,
    textvariable=price_var,
    font=("Tahoma", 12),
    width=65
)
price_entry.pack(padx=30, pady=10, ipady=5)

# ส่วนลด
tk.Label(
    root,
    text="กรอกส่วนลด (%):",
    font=("Tahoma", 11),
    bg="white"
).pack(anchor="w", padx=30, pady=(10, 0))

discount_entry = ttk.Spinbox(
    root,
    from_=0,
    to=100,
    increment=1,
    textvariable=discount_var,
    font=("Tahoma", 12),
    width=65
)
discount_entry.pack(padx=30, pady=10, ipady=5)

# เส้นแบ่ง
tk.Frame(
    root,
    bg="#dddddd",
    height=1
).pack(fill="x", padx=30, pady=30)

# ผลลัพธ์
result_discount = tk.Label(
    root, text="", font=("Tahoma", 12),
    bg="white", anchor="w"
)
result_discount.pack(fill="x", padx=30, pady=12)

result_price = tk.Label(
    root, text="", font=("Tahoma", 12),
    bg="white", anchor="w"
)
result_price.pack(fill="x", padx=30, pady=12)

result_vat = tk.Label(
    root, text="", font=("Tahoma", 12),
    bg="white", anchor="w"
)
result_vat.pack(fill="x", padx=30, pady=12)

result_total = tk.Label(
    root, text="", font=("Tahoma", 21, "bold"),
    bg="white", fg="#333333", anchor="w"
)
result_total.pack(fill="x", padx=30, pady=25)

# เส้นแบ่งด้านล่าง
tk.Frame(
    root,
    bg="#dddddd",
    height=1
).pack(fill="x", padx=30, pady=20)

# ชื่อผู้จัดทำ
tk.Label(
    root,
    text="จัดทำโดย:นายวชิระ ยมวนา ชั้น ม.405 เลขที่ 4 ",
    font=("Tahoma", 10),
    bg="white",
    fg="#555555"
).pack(anchor="w", padx=30)

# เริ่มต้นคำนวณ
calculate()

# เปิดโปรแกรม
root.mainloop()
