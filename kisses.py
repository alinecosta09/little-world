
import streamlit as st
import random

st.set_page_config(
    page_title="For you ❤️",
    page_icon="❤️"
)

st.markdown("""
<style>
.heart {
    position: fixed;
    bottom: -50px;
    animation: float 4s linear forwards;
    pointer-events: none;
    z-index: 9999;
}

@keyframes float {
    0% {
        transform: translateY(0) scale(0.7);
        opacity: 1;
    }
    100% {
        transform: translateY(-110vh) scale(1.5);
        opacity: 0;
    }
}

.message {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #e75480;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)


if st.button("Click me ❤️", use_container_width=True):

    st.markdown(
        '<div class="message">I LOVE YOU ❤️</div>',
        unsafe_allow_html=True
    )

    hearts = ""

    for i in range(35):
        position = random.randint(0, 95)
        delay = random.uniform(0, 2.5)
        size = random.randint(18, 35)

        hearts += f"""
        <div class="heart"
             style="left:{position}%;
                    font-size:{size}px;
                    animation-delay:{delay}s;">
            ❤️
        </div>
        """

    st.markdown(hearts, unsafe_allow_html=True)
