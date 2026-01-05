import streamlit as st
st.markdown("""
    <style>
    .main {
        background-color: #f0f8ff; /* light blue */
        padding: 20px;
        border-radius: 10px;
    }
    .stButton > button {
        background-color: orange;
        color: white;
    }
    .css-18ni7ap {
        background-color: #ffffff; /* White card background */
        border: 2px solid #1e90ff; /* Blue frame border */
        border-radius: 10px;
        padding: 20px;
    }
    </style>
""", unsafe_allow_html=True)
import streamlit as st
from PIL import Image


image = Image.open("photo.jpg")  # replace with your image file
st.image(image, width="stretch")

st.markdown("## 🧾 Customer Login Form")

with st.form("login_form"):
    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    age = st.number_input("Age", min_value=18)
    phone = st.text_input("Phone Number (10 digits)")
    email = st.text_input("Email (optional)")
    region = st.selectbox("Region", ["Select", "Dar es Salaam", "Arusha", "Dodoma", "Mwanza", "Mbeya"])
    sex = st.radio("Sex", ["Male", "Female", "Other"])
    
    submitted = st.form_submit_button("Submit")

    if submitted:
        if len(phone) != 10 or not phone.isdigit():
            st.error("⚠️ Phone number must be 10 digits.")
        elif region == "Select":
            st.error("⚠️ Please select a region.")
        else:
            st.success("✅ Form submitted successfully!")
            st.write("### Summary:")
            st.write(f"Name: {first_name} {last_name}")
            st.write(f"Age: {age}")
            st.write(f"Phone: {phone}")
            if email:
                st.write(f"Email: {email}")
            st.write(f"Region: {region}")
            st.write(f"Sex: {sex}")