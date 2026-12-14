import streamlit as st

# Example: converting Buddhist Era (พ.ศ.) to Common Era (ค.ศ.)
be_year = st.number_input("กรอกปี พ.ศ.", value=2569, step=1)
ce_year = int(be_year) - 543

st.header(f"ปี ค.ศ. คือ : {ce_year}")
