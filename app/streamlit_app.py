"""Proposed Streamlit demonstration UI scaffold."""
import streamlit as st

st.set_page_config(page_title="IT Ticket Intelligence", page_icon="🎫", layout="wide")
st.title("IT Support Ticket Intelligence")
st.caption("Internship project scaffold — model components are not yet connected.")

ticket_text = st.text_area("Describe the IT support issue", height=160,
                           placeholder="Example: My laptop cannot connect to office Wi-Fi.")

if st.button("Analyse ticket", type="primary"):
    if not ticket_text.strip():
        st.warning("Enter a ticket description first.")
    else:
        st.info("The UI is ready for integration. Connect validated API/model components before presenting predictions.")
