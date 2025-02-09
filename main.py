import streamlit as st

st.set_page_config(layout="wide")

col1 , col2 = st.columns(2)

with col1:
    st.image("images\photooo.jpg", width=400)

with col2:
    st.title("Niranjana K")
    content = """
            Hi! I am Niranjana, a fresher at IIT Tirupati, studying Mechanical Engineering.
            Despite my branch, I am passionate about coding and love exploring different domains
            in computer science. I have an intermediate level understanding of two programming
            languages - Python and C.
        """
    st.info(content)