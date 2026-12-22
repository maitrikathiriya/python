import streamlit as st

st.title("Text Components...")
st.title("title : My First Streamlit App.")
st.header("header : My Data Science Project.")
st.subheader("subheader : My First Streamlit App.")
st.write("write : Hello...!!")
st.text("text : I Am Learning Streamlit.")
st.code("print(code : My First Streamlit App.)", language="python")
st.caption("caption : My First Streamlit App.")
st.divider()
st.markdown("*markdown : My First Streamlit App.*")


st.title("Input Components...")
name = st.text_input("Enter Your Name : ")
st.write("Name : ", name)

age = st.number_input("Enter Your Age : ")
st.write("Age : ", age)

address = st.text_area("Enter Your Address")
st.write("Address:", address)

date = st.date_input("Select Date")
st.write("Selected Date:", date)

time = st.time_input("Select Time")
st.write("Selected Time:", time)

file = st.file_uploader("Upload CSV File")
if file is not None:
    st.success("File Uploaded Successfully...")

photo = st.camera_input("Take a Photo")
if photo is not None:
    st.image(photo)


st.title("Button Components...")
if st.button("Click Me"):
    st.success("Button Clicked!")

st.download_button(
    label="Download File",
    data="Hello Streamlit",
    file_name="demo.txt")

st.link_button(
    "Open Google",
    "https://www.google.com")


st.title("Selection Components...")
agree = st.checkbox("I Agree")
if agree:
    st.write("You Agree!")

gender = st.radio(
    "Select Gender",
    ["Male", "Female"])
st.write("Gender:", gender)

city = st.selectbox(
    "Select City",
    ["Surat", "Rajkot", "Ahmedabad"])
st.write("City:", city)

subjects = st.multiselect(
    "Select Subjects",
    ["Python", "Java", "C++", "SQL"])
st.write("Subjects:", subjects)

age = st.slider(
    "Select Your Age",
    1, 100, 20)
st.write("Age:", age)

level = st.select_slider(
    "Select Level",
    options=["Low", "Medium", "High"])
st.write("Level:", level)


st.title("Media Components...")
st.image("photo1.jpg")


st.title("Data Display Components...")
import pandas as pd
data = {
    "Name": ["Amit", "Ravi", "Neha"],
    "Marks": [80, 90, 85]}
df = pd.DataFrame(data)
st.dataframe(df)

st.table(df)

data = {
    "Name": "Amit",
    "Age": 20,
    "City": "Surat"}
st.json(data)

st.metric(
    label="Total Sales",
    value="50000",
    delta="5000")


st.title("Chart Components...")
import pandas as pd
data = pd.DataFrame({
    "Sales": [100, 200, 300, 400],
    "Profit": [20, 40, 60, 80]})

st.line_chart(data)

st.bar_chart(data)

st.area_chart(data)

st.scatter_chart(
    data,
    x="Sales",
    y="Profit")

import matplotlib.pyplot as plt
x = [1, 2, 3, 4]
y = [10, 20, 30, 40]
plt.plot(x, y)
st.pyplot(plt)

import plotly.express as px
df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Marks": [80, 90, 70]})
fig = px.bar(df, x="Name", y="Marks")
st.plotly_chart(fig)
