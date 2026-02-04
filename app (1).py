import streamlit as st
import pickle
import base64

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Flipkart Reviews",
    page_icon="cart",
    layout="centered"
)

# ------------------ Background Image Function ------------------
def set_background(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Set background
set_background(r"flipkart_image.png")

# ------------------ Load Model ------------------
@st.cache_resource
def load_model():
    with open("flipkart_lvsm.pkl", "rb") as file:
        model = pickle.load(file)
    return model

model = load_model()

# ------------------ UI ------------------
st.markdown(
    """
    <h1 style='
        color:#2874F0;
        font-family: Arial, Helvetica, sans-serif;
        font-weight:580;
        text-align:left;
    '>
     🛒&nbsp;Flipkart&nbsp;Reviews Classification
    </h1>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <p style='
        color:#2874F0;
        text-align:center;
        font-size:18px;
        margin-top:-10px;
    '>
    Predict the sentiment from Flipkart product reviews
    </p>
    """,
    unsafe_allow_html=True
)


user_input = st.text_area(
    "Enter Review",
    placeholder="Good Quality product..."
)

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter some text.")
    else:
        prediction = model.predict([user_input])[0]
        st.success(f"🎯 Predicted Category: **{prediction}**")

