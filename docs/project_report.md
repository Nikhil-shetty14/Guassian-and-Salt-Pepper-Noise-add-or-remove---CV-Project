# Project Report: Image Noise Addition and Removal

## 1. Introduction

The project explores methods for adding synthetic noise to images and removing it using classical denoising filters. The goal is to demonstrate the impact of noise on image quality and compare filter performance using quantitative metrics.

## 2. Objectives

- Implement Gaussian noise and Salt & Pepper noise generation
- Apply Gaussian, Median, Bilateral, and Averaging filters
- Compute PSNR, MSE, and SSIM to evaluate results
- Build a user interface for visual comparison and saving outputs

## 3. Methodology

The workflow consists of:

- Loading an input image
- Adding controlled noise variants
- Applying denoising filters
- Evaluating image quality metrics
- Displaying and saving results

## 4. Noise Models

### Gaussian Noise

Gaussian noise is modeled as additive noise with a normal distribution. It is common in electronic imaging sensors and low-light capture.

### Salt & Pepper Noise

Salt & Pepper noise randomly turns pixels to black or white. It represents impulse noise from transmission errors and faulty sensors.

## 5. Filters and Mathematical Background

### Gaussian Filter

A linear low-pass filter using a Gaussian kernel to smooth images while reducing high-frequency noise.

### Median Filter

A non-linear filter that replaces each pixel with the median of its local neighborhood. Very effective for impulse noise.

### Bilateral Filter

An edge-preserving filter that weights pixels by spatial proximity and intensity similarity.

### Averaging Filter

A simple mean filter that smooths the image by valuing all local neighbors equally.

## 6. Metrics

### Mean Squared Error (MSE)

Measures the average squared difference between original and denoised pixels.

### Peak Signal to Noise Ratio (PSNR)

A logarithmic measure of similarity between images. A higher PSNR indicates a cleaner denoised output.

### Structural Similarity Index (SSIM)

Evaluates the perceptual similarity between two images based on luminance, contrast, and structure.

## 7. Implementation

The project uses the following modular files:

- `app.py`: Streamlit GUI and application orchestration
- `filters.py`: Noise and filter functions
- `metrics.py`: Quality evaluation functions

## 8. Results

The application produces side-by-side local comparisons and saves denoised images to `output/`. Metrics are shown for every filter and noise combination.

## 9. Conclusion

The median filter is typically best for Salt & Pepper noise, while bilateral and Gaussian filters perform well on Gaussian noise. This project demonstrates how careful filter selection improves image restoration in practice.

## 10. Future Work

- Add deep learning denoising models
- Support video stream denoising
- Add batch processing for multiple images
- Add a comparison dashboard for more advanced metrics
