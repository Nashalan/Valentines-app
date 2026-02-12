import streamlit as st
import random
import os

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Happy Valentine’s Day 💖",
    page_icon="💘",
    layout="centered"
)

# -------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------
st.markdown("""
<style>
.stApp {
    background-color: #F6A5C0;  /* Baby pink */
}

.title {
    font-family: 'cursive';
    font-size: 48px;
    text-align: center;
    color: black;
    margin-bottom: 30px;
}

.caption {
    font-family: cursive;
    font-size: 22px;
    margin-top: 10px;
    color: black;
}

.question-small {
    text-align: center;
    font-size: 22px;
    color: black;
}

.question-big {
    text-align: center;
    font-size: 36px;
    font-weight: bold;
    color: black;
}

.message {
    text-align: center;
    font-size: 22px;
    color: darkred;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# TITLE
# -------------------------------------------------
st.markdown("<div class='title'>Happy Valentine’s Day 💘</div>", unsafe_allow_html=True)

# -------------------------------------------------
# MAIN IMAGE (initial)
# -------------------------------------------------
st.image("assets/newpic.jpg", use_container_width=True)
st.markdown("<div class='caption'>Our special moment ❤️</div>", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# -------------------------------------------------
# VALENTINE QUESTION
# -------------------------------------------------
st.markdown("""
<div class='question-small'>
I made this app just to ask you one thing…
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='question-big'>
Will you be my Valentine? 💖
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# BUTTONS
# -------------------------------------------------
col1, col2, col3 = st.columns([1,2,1])

with col2:
    yes_clicked = st.button("💖 YES 💖")
    no_clicked = st.button("💔 NO 💔")

# -------------------------------------------------
# LOVE MESSAGES & IMAGES
# -------------------------------------------------
# You can add more love messages here
love_messages = [
    """Hey Baby ❤️
I don’t think I can ever put into words how much you mean to me. 
We’ve been through so much together, and yet here we are stronger, closer, and still in love. 
If you weren’t in my life, I honestly don’t know where I’d be… probably lost. 
I just want to keep you happy, to keep you smiling, because your smile is everything to me. 
No matter how many hurdles come our way, I promise I’ll always be here for you. 
I can’t wait to celebrate more Valentines with you, making memories and loving you more every single day. 💕"""
]

# Images folder (only random love images)
love_images = [f"assets/{img}" for img in os.listdir("assets") if img.endswith((".jpg", ".png", ".jpeg")) and img != "newpic.jpg"]

# -------------------------------------------------
# YES BUTTON LOGIC
# -------------------------------------------------
if yes_clicked:
    st.balloons()
    st.markdown("<h2 style='text-align:center; color:black;'>YAY!! You just made me the happiest person ever 😭❤️</h2>", unsafe_allow_html=True)
    
    # Show random love message
    message = random.choice(love_messages)
    st.markdown(f"<div class='message'>{message}</div>", unsafe_allow_html=True)
    
    # Show random image
    if love_images:
        img = random.choice(love_images)
        st.image(img, use_container_width=True)

# -------------------------------------------------
# NO BUTTON LOGIC
# -------------------------------------------------
if no_clicked:
    st.markdown("<h2 style='text-align:center; color:black;'>Oh no! Maybe next time 😅💔</h2>", unsafe_allow_html=True)
