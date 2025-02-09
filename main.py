import streamlit as st
from PIL import Image

st.set_page_config(layout="wide")

col1 , col2 = st.columns(2)

with col1:
    image = Image.open("images\photo.jpg")
    new_image = image.resize((600,500))
    st.image(new_image)

with col2:
    st.title("Niranjana K")
    content = """
            Hi! I am Niranjana, a fresher at IIT Tirupati, studying Mechanical Engineering. Despite my branch, I am passionate about coding and love exploring different domains in computer science. I have an intermediate level understanding of two programming languages - Python and C.
        """
    st.subheader(content)

st.subheader("Here are some apps that I have built using Python. Feel free to contact me!")