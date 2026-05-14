# Image Noise Addition and Removal
<p align="center">
  <img src="public\1.png"  />
  <img src="public\2.png"  />
  <img src="public\3.png"  />
  <img src="public\4.png"  />
  <img src="public\5.png"  />
 
</p>

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.0+-green.svg)](https://opencv.org/)

## Project Overview

This final-year Computer Vision project demonstrates noise addition and removal using Gaussian noise and Salt & Pepper noise. The application uses OpenCV, NumPy, Matplotlib, and scikit-image to compare filter performance using PSNR, MSE, and SSIM metrics.

The project provides an interactive Streamlit web application for uploading images, applying noise, and comparing denoising filters in real-time.

## Features

- **Noise Addition**: Apply Gaussian noise and Salt & Pepper noise with adjustable intensity
- **Denoising Filters**: Compare performance of:
  - Gaussian Filter
  - Median Filter
  - Bilateral Filter
  - Averaging Filter
- **Real-time Comparison**: Side-by-side visualization using Matplotlib
- **Quality Metrics**: Automatic computation of PSNR, MSE, and SSIM for each filter
- **Image Saving**: All output images are automatically saved to the `output/` folder
- **Interactive GUI**: Streamlit interface with sliders for noise intensity and filter selection
- **Webcam Support**: Real-time denoising option for webcam input

## Project Structure

```
CV/
├── app.py                 # Main Streamlit application
├── filters.py             # Noise generation and filter implementations
├── metrics.py             # Image quality evaluation metrics
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── docs/                  # Documentation files
│   ├── architecture.mmd   # System architecture diagram
│   ├── flowchart.mmd      # Process flowchart
│   ├── ppt_content.md     # Presentation content
│   └── project_report.md  # Detailed project report
├── input/                 # Input images for testing
├── output/                # Generated denoised images
├── public/                # Static assets
└── Trail images/          # Test images
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup Steps

1. **Clone the repository** (if not already done):

   ```bash
   git clone <repository-url>
   cd CV
   ```

2. **Create a virtual environment**:

   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

1. Ensure the virtual environment is activated
2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
3. Open your browser to the URL displayed (usually `http://localhost:8501`)

### Using the Application

1. **Upload Image**: Use the file uploader to select an image from your computer
2. **Adjust Noise**: Use sliders to set Gaussian and Salt & Pepper noise intensity
3. **Select Filter**: Choose from available denoising filters
4. **View Results**: Compare original, noisy, and denoised images side-by-side
5. **Check Metrics**: Review PSNR, MSE, and SSIM values for each filter
6. **Save Results**: All processed images are automatically saved to the `output/` folder

### Webcam Mode

- Enable webcam option for real-time noise addition and removal
- Adjust parameters and see live results

## Dependencies

Key libraries used:

- `streamlit` - Web application framework
- `opencv-python` - Computer vision operations
- `numpy` - Numerical computations
- `matplotlib` - Data visualization
- `scikit-image` - Image processing
- `Pillow` - Image handling

See `requirements.txt` for complete list with versions.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Authors

- **Your Name** - _Initial work_ - [Your GitHub](https://github.com/yourusername)

## Acknowledgments

- OpenCV documentation and community
- Streamlit framework
- Scikit-image library contributors
- Computer Vision research community

## How it Works

1. Upload an image in the Streamlit sidebar
2. Adjust Gaussian variance and Salt & Pepper probability
3. Choose filters to compare
4. View original, noisy, and denoised results
5. Metrics and histograms are displayed automatically

## Explanations

### Gaussian Noise

Gaussian noise is additive noise with a normal distribution. It models sensor readout noise and is defined by its mean and variance.

- Mean controls the center of distribution
- Variance controls spread

### Salt and Pepper Noise

Salt and Pepper noise randomly replaces pixels with black or white values. It simulates impulse noise and typical transmission errors.

- Salt: white pixels
- Pepper: black pixels

## Filter Mathematics

### Gaussian Filter

A weighted average filter that uses a Gaussian kernel:
\[ G(x, y) = \frac{1}{2\pi\sigma^2} e^{-\frac{x^2 + y^2}{2\sigma^2}} \]
It smooths while preserving frequency components better than a box filter.

### Median Filter

A non-linear filter that replaces each pixel with the median of neighboring pixels. It is especially effective for Salt & Pepper noise.

### Bilateral Filter

A non-linear edge-preserving filter combining spatial and intensity-based weights:
\[ I*{filtered}(x) = \frac{1}{W_p} \sum*{y \in \Omega} G_s(||x-y||) G_r(|I(x)-I(y)|) I(y) \]

### Averaging Filter

Also called box filter, it replaces each pixel with the mean of its neighbors.

## Real-World Applications

- Medical image denoising
- Satellite image restoration
- Surveillance and security systems
- Preprocessing for object detection and recognition

## Flowchart

```mermaid
flowchart TD
  A[Start] --> B[Upload Image]
  B --> C[Add Gaussian Noise]
  B --> D[Add Salt & Pepper Noise]
  C --> E[Apply Selected Filters]
  D --> E
  E --> F[Compute MSE, PSNR, SSIM]
  F --> G[Display Results]
  G --> H[Save Output Images]
  H --> I[End]
```

## Architecture Diagram

```mermaid
flowchart LR
  subgraph UI
    U[Streamlit Interface]
  end
  subgraph Processing
    N[Noise Generation]
    F[Filter Module]
    M[Metrics Module]
  end
  subgraph Storage
    IN[input/]
    OUT[output/]
  end
  U --> N
  U --> F
  U --> M
  N --> F
  F --> M
  M --> U
  U --> OUT
  IN --> U
```

## Report and PPT

Detailed project report and slide content are available in the `docs/` folder:

- `docs/project_report.md`
- `docs/ppt_content.md`
- `docs/flowchart.mmd`
- `docs/architecture.mmd`

## Notes

- Place your input test images in the `input/` folder
- Output images are automatically written to `output/`
- For best results, use high-resolution color images
