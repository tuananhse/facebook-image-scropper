import streamlit as st
from PIL import Image
from streamlit_cropper import st_cropper
import os

# --- PAGE CONFIG ---
st.set_page_config(page_title="📸 Facebook Image Cropper", layout="wide")

# --- HEADER ---
st.title("📸 Facebook Image Cropper")
st.caption("Công cụ crop ảnh theo đúng tỉ lệ chuẩn Facebook (Post, Cover, Story...)")

# --- SIDEBAR CONFIG ---
st.sidebar.header("⚙️ Cấu hình crop")

fb_ratios = {
    "Facebook Post (1.91:1)": (1.91, 1),
    "Facebook Post (4:5)": (4, 5),
    "Facebook Cover (820x312)": (820, 312),
    "Facebook Story (9:16)": (9, 16),
    "Tùy chọn khác": None,
}

# ✅ Mặc định chọn “Facebook Post (4:5)”
default_index = list(fb_ratios.keys()).index("Facebook Post (4:5)")
preset_option = st.sidebar.selectbox(
    "Chọn loại ảnh Facebook:",
    list(fb_ratios.keys()),
    index=default_index,
)
custom_ratio = None
if preset_option == "Tùy chọn khác":
    aspect_choice = st.sidebar.radio(
        "Tỉ lệ khung ảnh:",
        ["1:1", "16:9", "4:3", "2:3", "Free"],
        horizontal=True,
    )
    aspect_dict = {
        "1:1": (1, 1),
        "16:9": (16, 9),
        "4:3": (4, 3),
        "2:3": (2, 3),
        "Free": None,
    }
    custom_ratio = aspect_dict[aspect_choice]

realtime_update = st.sidebar.checkbox("Cập nhật thời gian thực", value=True)
box_color = st.sidebar.color_picker("Màu khung crop", "#00FF00")

# --- MAIN AREA ---
uploaded_file = st.file_uploader("📂 Chọn ảnh để crop:", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    img = Image.open(uploaded_file)

    # Xác định tỉ lệ crop
    if preset_option == "Tùy chọn khác":
        aspect_ratio = custom_ratio
    else:
        aspect_ratio = fb_ratios[preset_option]

    # --- HIỂN THỊ ẢNH GỐC & CROP ---
    col1, col2 = st.columns(2)

 
    with col1:
        st.subheader("✂️ Thực hiện crop")

    # 👇 Xác định vùng crop ban đầu (bắt đầu từ góc trái)
    start_x = 0
    start_y = 0
    crop_width = int(img.width * 0.8)   # ví dụ crop 80% chiều rộng
    crop_height = int(crop_width * aspect_ratio[1] / aspect_ratio[0])

    # Đảm bảo không vượt quá chiều cao ảnh
    crop_height = min(crop_height, img.height)

    init_box = (start_x, start_y, start_x + crop_width, start_y + crop_height)

        cropped_img = st_cropper(
            img,
            realtime_update=realtime_update,
            box=init_box,  
            box_color=box_color,
            aspect_ratio=aspect_ratio,
        )

    # --- ẢNH SAU KHI CROP ---
    # Giảm kích thước hiển thị xuống chiều cao cố định
    # col_center = st.columns([1, 2, 1])[1]
    with col2:
        st.image(cropped_img, caption="Kết quả crop", use_container_width=False, width=400)

    # --- SAVE & DOWNLOAD SECTION ---
    st.divider()
    save_col1, save_col2 = st.columns([3, 1])
    with save_col1:
        filename = st.text_input("Tên file xuất:", "cropped_facebook_image.jpg")

    with save_col2:
        if st.button("💾 Lưu và tải xuống"):
            os.makedirs("images", exist_ok=True)
            output_path = os.path.join("images", filename)
            cropped_img.save(output_path, "JPEG")

            with open(output_path, "rb") as file:
                st.download_button(
                    label="⬇️ Tải ảnh xuống",
                    data=file,
                    file_name=filename,
                    mime="image/jpeg",
                )

            st.success(f"✅ Ảnh đã được lưu tại: `{output_path}`")

else:
    st.warning("⬆️ Hãy tải lên một ảnh để bắt đầu crop nhé!")

# --- FOOTER ---
st.markdown("---")
st.caption("© 2025 Facebook Image Cropper | Developed by Tony Nguyen 🧑‍💻")
