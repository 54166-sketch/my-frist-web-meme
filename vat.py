import streamlit as st

st.title("แอปพลิเคชันคำนวณส่วนลดและ VAT 7%")

price = st.number_input("กรอกราคาสินค้า (บาท):", min_value=0.0, value=0.0, step=1.0)
discount_pct = st.number_input(
    "ส่วนลด (%):", min_value=0.0, max_value=100.0, value=0.0, step=1.0
)

# คำนวณส่วนลดและราคาหลังหักส่วนลด
discount_amount = price * (discount_pct / 100)
discounted_price = price - discount_amount

# คำนวณ VAT 7% และราคาสุทธิ
vat = discounted_price * 0.07
net_price = discounted_price + vat

st.divider()
st.write(f"• ส่วนลด ({discount_pct:.0f}%): **-{discount_amount:,.2f}** บาท")
st.write(f"• ราคาหลังหักส่วนลด: **{discounted_price:,.2f}** บาท")
st.header(f"• ภาษีมูลค่าเพิ่ม (VAT 7%): {vat:,.2f} บาท")
st.header(f"• ราคาสุทธิ: {net_price:,.2f} บาท")

st.divider()
st.write("นายวชิระ ยมวนา เลขที่ 4  ม.4/5")
