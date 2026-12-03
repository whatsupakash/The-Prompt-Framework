import streamlit as st

from validator import validate_contact_form

st.set_page_config(page_title="Contact Us", page_icon="✉️", layout="centered")

st.title("Contact Us")
st.write("Have a question? Send us a message using the form below.")

with st.form("contact_form"):
    name = st.text_input("Your name")
    email = st.text_input("Email address")
    message = st.text_area("Your message")
    submitted = st.form_submit_button("Submit")

if submitted:
    errors = validate_contact_form(name, email, message)

    if errors:
        st.error("Please fix the following:")
        for error in errors:
            st.write(f"- {error}")
    else:
        st.success("Thank you! Your message has passed validation.")
        st.info("Demo only: your message has not been sent or saved.")
