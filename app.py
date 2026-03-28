import streamlit as st
from PIL import Image
import os

from llava_caption import generate_caption
from grounding_dino_detector import detect_objects

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="AI Caption Generator",
    page_icon="logo.jpeg",
    layout="wide"
)

# ---------- SIDEBAR ----------
st.sidebar.image("logo.jpeg", width=200)
st.sidebar.title("AI Caption Generator")

st.sidebar.markdown(
"""
### How it works

1️⃣ Object detection using GroundingDINO  
2️⃣ Caption generation using LLaVA  

This reduces hallucination and improves caption accuracy.
"""
)

# ---------- MAIN HEADER ----------
st.title("🧠 AI Image Caption Generator")
st.write("Upload an image and generate an AI caption.")

# ---------- FILE UPLOAD ----------
uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image_path = os.path.join(UPLOAD_FOLDER, uploaded_file.name)

    with open(image_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    image = Image.open(image_path)

    # resize large images to avoid llava crash
    image.thumbnail((1024,1024))
    image.save(image_path)

    col1, col2 = st.columns([1,1])

    # ---------- IMAGE ----------
    with col1:

        st.subheader("Uploaded Image")
        st.image(image, caption="Input Image")

    # ---------- ACTION PANEL ----------
    with col2:

        st.subheader("Generate Caption")

        generate = st.button("🚀 Generate Caption")

        if generate:

            try:

                with st.spinner("🔍 Detecting objects..."):
                    objects = detect_objects(image_path)

                st.success("Objects detected")

                if objects:

                    st.markdown("### Detected Objects")

                    for obj in objects:
                        st.markdown(f"- {obj}")

                else:
                    st.warning("No objects detected")

                with st.spinner("🧠 Generating caption..."):
                    caption = generate_caption(image_path, objects)

                st.success("Caption generated")

                st.markdown("### 📝 Generated Caption")
                st.info(caption)

            except Exception as e:

                st.error("Error while generating caption")
                st.code(str(e))
