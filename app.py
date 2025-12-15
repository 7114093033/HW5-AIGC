import streamlit as st


st.set_page_config(page_title="HW5-AIGC Multi-Page App", layout="wide")


st.title("HW5-AIGC Multi-Page App")
st.write(
    "Welcome! Use the sidebar to open Q1, Q2, or Q3. "
    "Each page currently shows placeholder content and can be expanded later."
)


st.subheader("Getting started")
st.write(
    "Select a page from the sidebar navigation. "
    "This landing page can be used for shared notes, links, or app-wide settings."
)


st.caption("Built with Streamlit. Update the pages in the `pages/` folder to add features.")
