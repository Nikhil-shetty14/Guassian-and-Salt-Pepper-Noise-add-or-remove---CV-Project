import os
import cv2
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from filters import (
    add_gaussian_noise,
    add_salt_pepper_noise,
    apply_averaging_filter,
    apply_bilateral_filter,
    apply_gaussian_filter,
    apply_median_filter,
)
from metrics import compute_mse, compute_psnr, compute_ssim


OUTPUT_DIR = "output"
NOISE_FILTERS = ["Gaussian Filter", "Median Filter", "Bilateral Filter", "Averaging Filter"]


def ensure_output_directory() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def save_image(image: np.ndarray, filename: str) -> str:
    path = os.path.join(OUTPUT_DIR, filename)
    cv2.imwrite(path, cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
    return path


def load_image_from_upload(uploaded_file) -> np.ndarray:
    file_bytes = np.frombuffer(uploaded_file.read(), np.uint8)
    image_bgr = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if image_bgr is None:
        raise ValueError("Unable to read the uploaded image. Please upload a valid PNG or JPG file.")
    return cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)


def plot_histogram_comparison(original: np.ndarray, noisy: np.ndarray, denoised: np.ndarray, title: str) -> None:
    fig, axes = plt.subplots(3, 1, figsize=(8, 8), tight_layout=True)
    for ax, image, label in zip(axes, [original, noisy, denoised], ["Original", "Noisy", "Denoised"]):
        if image.ndim == 3:
            for idx, color in enumerate(["r", "g", "b"]):
                ax.hist(image[..., idx].ravel(), bins=256, color=color, alpha=0.5, label=f"{color.upper()} channel")
        else:
            ax.hist(image.ravel(), bins=256, color="gray", alpha=0.7)
        ax.set_title(f"{title} - {label} Histogram")
        ax.set_xlim(0, 255)
        ax.legend()
    st.pyplot(fig)


def apply_filter(image: np.ndarray, filter_name: str) -> np.ndarray:
    if filter_name == "Gaussian Filter":
        return apply_gaussian_filter(image, kernel_size=5, sigma=1.5)
    if filter_name == "Median Filter":
        return apply_median_filter(image, kernel_size=5)
    if filter_name == "Bilateral Filter":
        return apply_bilateral_filter(image, diameter=9, sigma_color=75, sigma_space=75)
    if filter_name == "Averaging Filter":
        return apply_averaging_filter(image, kernel_size=5)
    return image


def format_metrics(original: np.ndarray, denoised: np.ndarray) -> dict:
    return {
        "MSE": compute_mse(original, denoised),
        "PSNR": compute_psnr(original, denoised),
        "SSIM": compute_ssim(original, denoised),
    }


def show_image_grid(images: list, titles: list) -> None:
    cols = st.columns(len(images))
    for col, image, title in zip(cols, images, titles):
        col.image(image, caption=title, use_column_width=True)


def run_webcam_denoising(filter_name: str) -> None:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        st.error("Unable to open webcam. Please check your camera and permissions.")
        return

    st.warning("Webcam denoising is running in a separate OpenCV window. Press 'q' to quit.")
    while True:
        ret, frame_bgr = cap.read()
        if not ret:
            break
        image_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        denoised = apply_filter(image_rgb, filter_name)
        combined = np.concatenate((image_rgb, denoised), axis=1)
        cv2.putText(combined, "Original", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(combined, "Denoised", (image_rgb.shape[1] + 20, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imshow("Webcam Denoising", cv2.cvtColor(combined, cv2.COLOR_RGB2BGR))
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


def main() -> None:
    st.set_page_config(page_title="Image Noise Addition and Removal", layout="wide")
    st.title("Image Noise Addition and Removal using Gaussian and Salt & Pepper Noise")
    st.markdown(
        "This project demonstrates image denoising using OpenCV filters and computes PSNR, MSE, and SSIM metrics."
    )

    ensure_output_directory()

    with st.sidebar:
        st.header("Controls")
        uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
        gaussian_variance = st.slider("Gaussian noise variance", 0.001, 0.1, 0.01, 0.001)
        sp_amount = st.slider("Salt & Pepper noise probability", 0.0, 0.1, 0.03, 0.005)
        selected_filters = st.multiselect("Select filters to compare", NOISE_FILTERS, default=NOISE_FILTERS)
        show_histogram = st.checkbox("Show histogram comparison", value=True)
        enable_webcam = st.checkbox("Enable webcam denoising", value=False)
        webcam_filter = st.selectbox("Webcam filter", NOISE_FILTERS)

    if uploaded_file is None:
        st.info("Upload an image from the sidebar to begin.")
        return

    try:
        original = load_image_from_upload(uploaded_file)
    except ValueError as err:
        st.error(str(err))
        return

    st.subheader("Original and Noisy Images")
    gaussian_noise_image = add_gaussian_noise(original, mean=0.0, var=gaussian_variance)
    sp_noise_image = add_salt_pepper_noise(original, salt_prob=sp_amount, pepper_prob=sp_amount)

    show_image_grid(
        [original, gaussian_noise_image, sp_noise_image],
        ["Original Image", "Gaussian Noise", "Salt & Pepper Noise"],
    )

    save_image(original, "original.png")
    save_image(gaussian_noise_image, "noisy_gaussian.png")
    save_image(sp_noise_image, "noisy_salt_pepper.png")

    if not selected_filters:
        st.warning("Please select at least one filter to compare the denoised outputs.")
        return

    for noise_type, noisy_image in [("Gaussian Noise", gaussian_noise_image), ("Salt & Pepper Noise", sp_noise_image)]:
        st.subheader(f"Denoising Results for {noise_type}")
        columns = st.columns(len(selected_filters))
        metrics_rows = []
        for col, filter_name in zip(columns, selected_filters):
            denoised_image = apply_filter(noisy_image, filter_name)
            save_path = save_image(denoised_image, f"denoised_{noise_type.replace(' ', '_').lower()}_{filter_name.replace(' ', '_').lower()}.png")
            col.image(denoised_image, caption=f"{filter_name}", use_column_width=True)
            stats = format_metrics(original, denoised_image)
            metrics_rows.append((filter_name, stats, save_path))

        st.markdown("**Metrics for each filter:**")
        for filter_name, stats, save_path in metrics_rows:
            st.markdown(
                f"- **{filter_name}**: MSE = {stats['MSE']:.2f}, PSNR = {stats['PSNR']:.2f} dB, SSIM = {stats['SSIM']:.4f}"
            )
            st.markdown(f"Saved: `{save_path}`")

        if show_histogram:
            st.markdown(f"#### Histogram comparison for {noise_type}")
            best_denoised = apply_filter(noisy_image, selected_filters[0])
            plot_histogram_comparison(original, noisy_image, best_denoised, noise_type)

    if enable_webcam:
        st.subheader("Real-time Webcam Denoising")
        st.write("Click the button below to open the webcam window. Press 'q' to quit.")
        if st.button("Launch Webcam Denoising"):
            run_webcam_denoising(webcam_filter)

    st.success("Denoising complete. Output images are saved to the output folder.")


if __name__ == "__main__":
    main()
