import streamlit as st
from PIL import Image
import numpy as np
import cv2
import io

# ----------------- Page Config -----------------
st.set_page_config(
    page_title="💎 Advanced Image Enhancer",
    layout="wide",
    page_icon="🖼️"
)

# ----------------- Header -----------------
st.markdown("""
    <div style='text-align:center; padding:10px; background-color:#4CAF50; border-radius:10px'>
        <h1 style='color:white;'>Advanced Image Enhancement App</h1>
        <p style='color:white;'>Compare original and enhanced images side-by-side with interactive controls</p>
    </div>
""", unsafe_allow_html=True)

# ----------------- Upload -----------------
uploaded_file = st.file_uploader("📤 Upload an image", type=["jpg","jpeg","png"])

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

    # ----------------- Sidebar Controls -----------------
    st.sidebar.header("Enhancement Controls")
    gamma = st.sidebar.slider("Gamma (Brightness)", 0.1, 3.0, 1.0, 0.05, help="Adjust perceptual brightness")
    brightness = st.sidebar.slider("Brightness", 0.5, 3.0, 1.0, 0.05, help="Linear brightness adjustment")
    contrast = st.sidebar.slider("Contrast", 0.5, 3.0, 1.0, 0.05, help="Linear contrast adjustment")
    saturation = st.sidebar.slider("Saturation", 0.0, 3.0, 1.0, 0.05, help="Color intensity adjustment")

    # ----------------- Image Enhancement -----------------
    # Gamma Correction
    invGamma = 1.0 / gamma
    table = np.array([((i / 255.0) ** invGamma) * 255 for i in np.arange(256)]).astype("uint8")
    img_enhanced = cv2.LUT(img_cv, table)

    # Convert to HSV for brightness/contrast/saturation
    hsv = cv2.cvtColor(img_enhanced, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[...,1] *= saturation
    hsv[...,1] = np.clip(hsv[...,1], 0, 255)
    hsv[...,2] = hsv[...,2]*contrast + (brightness-1)*128
    hsv[...,2] = np.clip(hsv[...,2], 0, 255)
    img_enhanced = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    enhanced_pil = Image.fromarray(cv2.cvtColor(img_enhanced, cv2.COLOR_BGR2RGB))

    # ----------------- Tabs -----------------
    tabs = st.tabs(["Preview", "Download"])

    with tabs[0]:
        st.subheader("Compare Original vs Enhanced")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("<h3 style='text-align:center'>Original</h3>", unsafe_allow_html=True)
            st.image(image, use_column_width=True)
        with col2:
            st.markdown("<h3 style='text-align:center'>Enhanced</h3>", unsafe_allow_html=True)
            st.image(enhanced_pil, use_column_width=True)

    with tabs[1]:
        st.subheader("Download Enhanced Image")
        buf = io.BytesIO()
        enhanced_pil.save(buf, format="PNG")
        st.download_button("⬇️ Download PNG", buf.getvalue(), "enhanced_image.png", "image/png")

else:
    st.info("Please upload an image to start enhancing.")
