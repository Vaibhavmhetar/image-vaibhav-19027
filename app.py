import streamlit as st
from PIL import Image
from io import BytesIO

# 🎨 App Setup
st.set_page_config(page_title="🖼️ Image Cropper", layout="wide")
st.title("🖼️ Image Cropper with Comparison View")

# 📁 Upload Section
uploaded_file = st.file_uploader("Upload an Image", type=["png", "jpg", "jpeg", "webp"])

if uploaded_file:
    img = Image.open(uploaded_file).convert("RGBA")
    st.subheader("Original Image")
    st.image(img, use_container_width=True)

    st.markdown("---")
    st.subheader("Enter Crop Coordinates")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        x = st.number_input("Left (X)", min_value=0, max_value=img.width, value=0)
    with col2:
        y = st.number_input("Top (Y)", min_value=0, max_value=img.height, value=0)
    with col3:
        w = st.number_input("Width", min_value=1, max_value=img.width - x, value=100)
    with col4:
        h = st.number_input("Height", min_value=1, max_value=img.height - y, value=100)

    # ✂️ Crop and Show
    if st.button("Crop Image"):
        cropped = img.crop((x, y, x + w, y + h))

        st.subheader("🖼️ Comparison View")
        col1, col2 = st.columns(2)

        with col1:
            st.image(img, caption="Original Image", use_container_width=True)
        with col2:
            st.image(cropped, caption="Cropped Image", use_container_width=True)

        # 📦 Download Format
        file_format = st.selectbox("Download Format", ["PNG", "JPG", "WEBP"])
        buf = BytesIO()
        save_format = "JPEG" if file_format == "JPG" else file_format
        cropped.convert("RGB").save(buf, format=save_format)

        st.download_button(
            label=f"📥 Download Cropped Image as {file_format}",
            data=buf.getvalue(),
            file_name=f"cropped_image.{file_format.lower()}",
            mime=f"image/{'jpeg' if file_format == 'JPG' else file_format.lower()}",
        )
