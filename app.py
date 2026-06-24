import streamlit as st
import cv2
import numpy as np
from PIL import Image

def apply_gaussian_filter(image_array, ksize):
    # ガウシアンブラーのカーネルサイズは正の奇数である必要があるための補正処理
    if ksize % 2 == 0:
        ksize += 1
    blurred_image = cv2.GaussianBlur(image_array, (ksize, ksize), 0)
    return blurred_image

st.title("カメラ画像のガウシアンフィルタ処理")

# Session State を初期化し、デフォルト値を設定
if "blur_strength" not in st.session_state:
    st.session_state.blur_strength = 5

# スライダーの配置（動的パラメータ変更）
# スライダーを動かすとスクリプトが再実行され、新しい値が session_state に保存される
st.session_state.blur_strength = st.slider(
    "ぼかしの強さ (カーネルサイズ)",
    min_value=1,
    max_value=51,
    step=2,
    value=st.session_state.blur_strength
)

# ローカルカメラの起動と静止画の取得
img_file_buffer = st.camera_input("カメラで撮影")

# 画像が撮影された場合のみ処理を実行
if img_file_buffer is not None:
    # 画像データをPillowで開き、OpenCVで処理できるNumPy配列に変換
    image = Image.open(img_file_buffer)
    img_array = np.array(image)

    # session_state に保持されているスライダーの値を引数にして関数を呼び出す
    processed_img = apply_gaussian_filter(img_array, st.session_state.blur_strength)

    # 処理結果の表示
    st.image(
        processed_img,
        caption=f"フィルタ処理結果 (カーネルサイズ: {st.session_state.blur_strength})",
        width="stretch"
    )