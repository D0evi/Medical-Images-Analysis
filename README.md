# Medical Image Analysis

A collection of six end-to-end **Medical Image Analysis** computational notebooks implementing core filtering, registration, segmentation, and neural network algorithms **from scratch** in Python (`NumPy`, `SciPy`, `NiBabel`, `Matplotlib`) on real 3D CT/MR medical imaging volumes.

## Modules Overview

| # | Module | Key Methods Implemented | Modality / Data |
| :-: | :--- | :--- | :--- |
| **01** | [DCT Smoothing & B-spline Interpolation](01_smoothing_and_interpolation/01_smoothing_and_interpolation.ipynb) | 1D/2D Discrete Cosine Transform (DCT) smoothing, B-spline basis interpolation & resampling | 3D Abdomen MR/CT (`.nii.gz`) |
| **02** | [Landmark-Based Registration](02_landmark_registration/02_landmark_registration.ipynb) | Anatomical landmark selection, rigid & affine closed-form alignment, 3D volume resampling | 3D Medical Volumes (`.nii.gz`) |
| **03** | [Intensity-Based Registration](03_intensity_registration/03_intensity_registration.ipynb) | World-to-voxel geometry & overlays, joint histogram/entropy, Negative Mutual Information (NMI) optimization | Multimodal 3D Volumes (`.nii.gz`) |
| **04** | [Nonlinear Registration](04_nonlinear_registration/04_nonlinear_registration.ipynb) | 1D & 2D Gauss-Newton optimization, nonlinear deformation fields via 2D Discrete Sine Transform (DST) basis functions | 3D Lung CT inhale/exhale (`.nii.gz`) |
| **05** | [Model-Based Segmentation](05_model_based_segmentation/05_model_based_segmentation.ipynb) | Gaussian Mixture Model (GMM) via Expectation-Maximization (EM) with joint MR bias-field estimation & correction | Brain MR slices (`.npz`) |
| **06** | [Neural Networks for Segmentation](06_neural_networks/06_neural_networks.ipynb) | From-scratch neural network training, pixel-wise tissue classification, and outer body boundary segmentation | Medical image slices (`.npz`) |

## Visual Highlights

### Nonlinear 2D Lung CT Registration (Gauss-Newton + DST Basis)
![Nonlinear Registration Preview](assets/nonlinear_registration_preview.png)

### Model-Based MR Segmentation & Bias Field Correction (EM / GMM)
![Model-Based Segmentation Preview](assets/bias_field_segmentation_preview.png)

### Neural Network Segmentation
![Neural Network Segmentation Preview](assets/neural_network_segmentation_preview.png)

## Repository Structure

```text
.
├── 01_smoothing_and_interpolation/
│   ├── 01_smoothing_and_interpolation.ipynb
│   └── AbdomenMRCT_0003_0000.nii.gz
├── 02_landmark_registration/
│   ├── 02_landmark_registration.ipynb
│   ├── fixed.nii.gz
│   ├── moving.nii.gz
│   └── viewer.py
├── 03_intensity_registration/
│   ├── 03_intensity_registration.ipynb
│   ├── fixed.nii.gz
│   ├── moving.nii.gz
│   ├── moving_easy.nii.gz
│   └── viewer.py
├── 04_nonlinear_registration/
│   ├── 04_nonlinear_registration.ipynb
│   ├── LungCT_0001_0000.nii.gz
│   └── LungCT_0001_0001.nii.gz
├── 05_model_based_segmentation/
│   ├── 05_model_based_segmentation.ipynb
│   └── input_data.npz
├── 06_neural_networks/
│   ├── 06_neural_networks.ipynb
│   └── input_data.npz
├── assets/
├── requirements.txt
└── README.md
```

## Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/D0evi/Medical-Images-Analysis.git
cd Medical-Images-Analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch Jupyter Notebook / Lab
jupyter lab
```

All notebooks include pre-rendered outputs so they can also be inspected directly on GitHub.
