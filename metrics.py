import numpy as np
from skimage.metrics import peak_signal_noise_ratio, structural_similarity


def compute_mse(reference: np.ndarray, target: np.ndarray) -> float:
    """Compute mean squared error between two images."""
    reference = reference.astype(np.float64)
    target = target.astype(np.float64)
    mse_value = np.mean((reference - target) ** 2)
    return float(mse_value)


def compute_psnr(reference: np.ndarray, target: np.ndarray, data_range: int = 255) -> float:
    """Compute Peak Signal to Noise Ratio."""
    return float(peak_signal_noise_ratio(reference, target, data_range=data_range))


def compute_ssim(reference: np.ndarray, target: np.ndarray, data_range: int = 255) -> float:
    """Compute Structural Similarity Index using current skimage API."""
    channel_axis = -1 if reference.ndim == 3 else None
    min_dim = min(reference.shape[0], reference.shape[1])
    if min_dim >= 3:
        win_size = min(7, min_dim if min_dim % 2 == 1 else min_dim - 1)
        return float(
            structural_similarity(
                reference,
                target,
                data_range=data_range,
                channel_axis=channel_axis,
                win_size=win_size,
            )
        )
    return float(
        structural_similarity(
            reference,
            target,
            data_range=data_range,
            channel_axis=channel_axis,
        )
    )
