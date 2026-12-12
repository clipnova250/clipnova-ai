
import streamlit as st

st.set_page_config(
    page_title="ClipNova AI",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 ClipNova AI")
st.subheader("Turn long videos into short-form content")

st.write(
    "Upload your video and prepare it for AI clipping."
)

st.divider()

st.header("📁 Upload your video")

video = st.file_uploader(
    "Choose a video from your phone",
    type=["mp4", "mov", "m4v", "webm"]
)

if video is not None:
    st.success("Video uploaded successfully!")

    st.video(video)

    st.write("**File name:**", video.name)
    st.write(
        "**File size:**",
        round(video.size / (1024 * 1024), 2),
        "MB"
    )

    st.divider()

    st.header("⚙️ Clip settings")

    duration = st.selectbox(
        "Clip duration",
        [20, 30, 45, 60],
        format_func=lambda x: f"{x} seconds"
    )

    number = st.selectbox(
        "Number of clips",
        [5, 10, 15, 20]
    )

    permission = st.checkbox(
        "I own this video or have permission "
        "to edit and process it."
    )

    if st.button("🚀 Prepare Clips"):
        if not permission:
            st.warning("Please confirm your video rights.")
        else:
            st.success("Video is ready for processing!")

            st.write("Duration:", duration, "seconds")
            st.write("Number of clips:", number)

            st.info(
                "Video upload and preview are working. "
                "AI clip generation is the next development step."
            )

else:
    st.info("Upload a video to get started.")

st.divider()

st.caption("ClipNova AI | Create. Clip. Share.")
