

import streamlit as st
import re

st.set_page_config(
    page_title="ClipNova AI",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 ClipNova AI")
st.subheader("Turn long videos into short-form content")

st.markdown(
    "Create engaging clips for YouTube Shorts, "
    "Instagram Reels and more."
)

st.divider()

st.header("🎥 Video input")

video_url = st.text_input(
    "Paste your YouTube video link",
    placeholder="https://www.youtube.com/watch?v=..."
)

st.header("⚙️ Clip settings")

clip_length = st.selectbox(
    "Preferred clip length",
    ["20 seconds", "30 seconds", "45 seconds", "60 seconds"]
)

clip_count = st.selectbox(
    "Number of clips",
    [5, 10, 15, 20]
)

st.header("🔐 Creator permission")

permission = st.checkbox(
    "I own this video or have permission from "
    "the copyright owner to process and edit it."
)

if st.button("🚀 Generate Clips", use_container_width=True):

    if not video_url:
        st.error("Please enter a YouTube link.")

    elif not re.match(
        r"^(https?://)?(www\.)?(youtube\.com|youtu\.be)/",
        video_url.strip()
    ):
        st.error("Please enter a valid YouTube link.")

    elif not permission:
        st.warning("Please confirm that you have permission.")

    else:
        st.success("Video link accepted!")
        st.info(
            "Your settings have been saved for this demo. "
            "Automatic clip generation is coming in a future version."
        )

        st.write("**Selected settings**")
        st.write("Clip length:", clip_length)
        st.write("Number of clips:", clip_count)

st.divider()

st.caption("ClipNova AI | Create. Clip. Share.")
st.caption("Only process videos you own or are authorized to use.")
