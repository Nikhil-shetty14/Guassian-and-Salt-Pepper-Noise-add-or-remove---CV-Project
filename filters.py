import cv2
import numpy as np


def add_gaussian_noise(image: np.ndarray, mean: float = 0.0, var: float = 0.01) -> np.ndarray:
    """Add Gaussian noise to an image."""
    image_float = image.astype(np.float32) / 255.0
    sigma = np.sqrt(var)
    gauss = np.random.normal(mean, sigma, image_float.shape).astype(np.float32)
    noisy = image_float + gauss
    noisy = np.clip(noisy, 0.0, 1.0)
    return (noisy * 255).astype(np.uint8)


def add_salt_pepper_noise(image: np.ndarray, salt_prob: float = 0.01, pepper_prob: float = 0.01) -> np.ndarray:
    """Add Salt and Pepper noise to an image."""
    noisy = image.copy()
    height, width = noisy.shape[:2]
    probs = np.random.rand(height, width)

    salt_mask = probs < salt_prob
    pepper_mask = probs > 1.0 - pepper_prob

    if noisy.ndim == 3:
        noisy[salt_mask] = [255, 255, 255]
        noisy[pepper_mask] = [0, 0, 0]
    else:
        noisy[salt_mask] = 255
        noisy[pepper_mask] = 0

    return noisy


def apply_gaussian_filter(image: np.ndarray, kernel_size: int = 5, sigma: float = 1.0) -> np.ndarray:
    """Apply Gaussian smoothing filter."""
    kernel_size = max(3, kernel_size if kernel_size % 2 == 1 else kernel_size + 1)
    return cv2.GaussianBlur(image, (kernel_size, kernel_size), sigma)


def apply_median_filter(image: np.ndarray, kernel_size: int = 5) -> np.ndarray:
    """Apply Median filter for salt and pepper noise reduction."""
    kernel_size = max(3, kernel_size if kernel_size % 2 == 1 else kernel_size + 1)
    return cv2.medianBlur(image, kernel_size)


def apply_bilateral_filter(image: np.ndarray, diameter: int = 9, sigma_color: int = 75, sigma_space: int = 75) -> np.ndarray:
    """Apply Bilateral filter to preserve edges while denoising."""
    return cv2.bilateralFilter(image, diameter, sigma_color, sigma_space)


def apply_averaging_filter(image: np.ndarray, kernel_size: int = 5) -> np.ndarray:
    """Apply Averaging filter (box filter)."""
    kernel_size = max(3, kernel_size if kernel_size % 2 == 1 else kernel_size + 1)
    kernel = np.ones((kernel_size, kernel_size), np.float32) / (kernel_size * kernel_size)
    return cv2.filter2D(image, -1, kernel)
