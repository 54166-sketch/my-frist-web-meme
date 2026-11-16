
price = float(input("ราคาสินค้าเต็ม (บาท): "))
disc_pct = float(input("เปอร์เซ็นต์ส่วนลด (%): "))
disc = price * (disc_pct / 100)  # ส่วนลดที่คำนวณได้[cite: 1, 2]
vat = (price - disc) * 0.07  # คำนวณ VAT 7%[cite: 1, 2]
total = (price - disc) + vat  # ราคาสุทธิที่ต้องจ่าย[cite: 1, 2]
print("-" * 30)
print(f"ราคาเต็ม: {price:,.2f} บาท (ลด {disc_pct:g}%)")
print(f"ส่วนลด: {disc:,.2f} บาท")
print(f"ภาษี 7%: {vat:,.2f} บาท")
print(f"ราคาสุทธิ: {total:,.2f} บาท")
