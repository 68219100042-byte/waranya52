#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="EasyStay",
    page_icon="🏨🛏️"
)

#กำหนดราคาคีย์การ์ด
prices = {
    "StandardVillad":1500,
    "Deluxe Pool View":2800 ,
    "Luxury Private Pool Villa":4500
}

#แสดงหัวข้อเว็บไซต์
st.title("🏨🛏️EasyStay")
st.write("ระบบจำหน่ายคีย์การ์ดออนไลน์")

st.divider()

#แสดงประเภทคีย์การ์ด
st.subheader("ประเภทคีย์การ์ด")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Standard Villad")
  st.write("1,500 บาท")

with col2:
  st.info("Deluxe Pool View")
  st.write("2,800 บาท")

with col3:
  st.info("Luxury Private Pool Villa")
  st.write("4,500 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทคีย์การ์ด",
    ["Standard Villad","Deluxe Pool View","Luxury Private Pool Villa"]
)
quantity = st.number_input(
    "จำนวนคีย์การ์ด",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาคีย์การ์ด
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อคีย์การ์ด: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทคีย์การ์ด:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อคีย์การ์ด:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("EasyStay")
