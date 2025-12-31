import streamlit as st
from PIL import Image
import pandas

st.set_page_config(layout="wide")

col1 , col2 = st.columns(2)

with col1:
    image = Image.open("images\photo.jpg")
    new_image = image.resize((550,450))
    st.image(new_image)

with col2:
    st.title("XXX")
    content = """
            XXX
        """
    st.subheader(content)

st.subheader("Here are some apps that I have built using Python. Feel free to contact me!")

col3 , empty_col, col4 = st.columns([1.5,0.5,1.5])

dataframe = pandas.read_csv("data.csv", sep = ";")

with col3:
    st.write("\n")
    for index , row in dataframe[0:6].iterrows():
        st.header(row["title"])
        st.image(row["image"], width= 550)
        st.subheader(row["description"])
        st.write(f"[Source Code]({row['url']})")

with col4:
    st.write("\n")
    for index , row in dataframe[6:11].iterrows():
        st.header(row["title"])
        st.image(row["image"], width= 550)
        st.subheader(row["description"])
        st.write(f"[Source Code]({row['url']})") 
