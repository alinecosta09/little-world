
import streamlit as st

st.set_page_config(
    page_title="A Little World for You",
    page_icon="❤️"
)

st.title("A Little World for My Love")

st.write("Hey, baby! I made something special for you. Hope you like it :)")

if "surprise_open" not in st.session_state:
    st.session_state.surprise_open = False

if st.button("Click me ❤️"):
    st.session_state.surprise_open = True

if st.session_state.surprise_open:
    st.write("Sending you a thousand kisses!")
    st.markdown(
    "<h1 style='text-align: center;'>💋 💗 💋 💗 💋</h1>",
    unsafe_allow_html=True
    
)

st.write("One more surprise")

if "surprise2_open" not in st.session_state:
    st.session_state.surprise2_open = False

if st.button("Click me again ❤️"):
    st.session_state.surprise2_open = True

if st.session_state.surprise2_open:
    st.write("Love you ❤️")
    st.markdown(
    "<h1 style='text-align: center;'> ❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️ </h1>",
    unsafe_allow_html=True
)

