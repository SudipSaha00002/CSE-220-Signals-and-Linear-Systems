# CSE 220: Signals and Linear Systems

This repository contains implementation code and specifications for **CSE 220: Signals and Linear Systems** coursework. It covers fundamental concepts of continuous and discrete-time signal processing, system properties, and transformations using Python.

---

## 📁 Repository Structure

```directory
.
├── .gitignore
├── README.md
├── Offline Specification/
│   ├── CSE220_offline_1.pdf      # Spec: Convolution (LTI Systems)
│   ├── Offline_2.pdf             # Spec: Fourier Series
│   ├── Offline_3.pdf             # Spec: Fourier Transform (Signal Denoising)
│   └── offline_4.pdf             # Spec: DFT & FFT
├── Offline-1 (Convolution)/
│   ├── Continuous_Signal.py      # LTI Continuous convolution & decomposition
│   └── Discrete_Signal.py        # LTI Discrete convolution & impulse responses
├── Offline-2 (Fourier Series)/
│   └── 2105152.py                # Fourier Series expansion & waveform approximations
├── Offline-3 (Fourier Transform)/
│   ├── FT_basic.py               # Continuous FT & Inverse FT of standard functions
│   ├── audio_processing.py       # Audio denoising via custom FT & IFT
│   └── buzzjc.wav                # Original noisy audio file
└── Offline-4 ( DFT & FFT)/
    ├── Task_1.py                 # Cross-correlation based distance estimation
    └── Task_2.py                 # Custom Radix-2 FFT/IFFT implementation & benchmarks
```

---

## 🛠️ Prerequisites & Setup

Ensure you have Python 3.8+ installed. You can install all required dependencies (NumPy, Matplotlib, SciPy) by running:

```bash
pip install numpy matplotlib scipy
```

---

## 📘 Topics & Implementations

### 1. Convolution and LTI Systems (`Offline-1`)
*   **Continuous-Time Convolution:** Focuses on approximating LTI continuous-time system outputs using impulse decomposition (splitting signals into narrow rectangles scaled by $\Delta$ and summing their shifted impulse responses).
*   **Discrete-Time Convolution:** Explores convolution sum evaluation, system properties, and visualizing step and impulse responses.
*   **Visualization:** Compares numerical approximations against theoretical analytical responses as $\Delta \to 0$.

### 2. Fourier Series Expansion (`Offline-2`)
*   **Harmonic Approximation:** Computes Fourier coefficients ($a_0$, $a_n$, $b_n$) using the Trapezoidal rule for numerical integration.
*   **Waveforms Supported:** Square, Sawtooth, Triangle, Sine, and Cosine waves.
*   **Gibbs Phenomenon:** Visualizes how increasing the number of terms ($N$) improves the reconstruction quality of discontinuous functions.

### 3. Continuous Fourier Transform (`Offline-3`)
*   **Custom FT & IFT:** Integrates analytical functions (Rectangular, Parabolic, Triangular, Sawtooth) in frequency and time domains using custom numerical trapezoidal integration.
*   **Audio Processing (Denoising):** 
    *   Loads a noisy `.wav` file (`buzzjc.wav`).
    *   Transforms it to the frequency domain using custom FT.
    *   Filters out noise by removing low-amplitude frequency components (using percentile-based thresholding).
    *   Reconstructs the denoised signal using Inverse Fourier Transform (IFT) and saves it as `denoised_audio.wav`.

### 4. Discrete & Fast Fourier Transforms (`Offline-4`)
*   **Task 1: Time Delay & Distance Estimation:**
    *   Generates a original signal and copies it with noise and a random phase/sample shift at a second station.
    *   Computes the custom DFT of both signals.
    *   Applies cross-correlation in the frequency domain ($X(\omega) \cdot Y^*(\omega)$) and takes the Inverse DFT (IDFT) to find the exact sample lag.
    *   Estimates the distance between the two stations using wave velocity.
*   **Task 2: Radix-2 Cooley-Tukey FFT:**
    *   Implements recursive divide-and-conquer $O(N \log N)$ FFT and IFFT (using conjugate symmetry).
    *   Runs performance comparisons (execution time) against the $O(N^2)$ direct DFT and IDFT across powers of 2.

---

## 🚀 Running the Scripts

Navigate into any assignment directory and run the corresponding script:

```bash
# Example: Running the DFT & FFT performance benchmark
cd "Offline-4 ( DFT & FFT)"
python Task_2.py
```

---

## 🔒 License & Academic Integrity

This project is intended solely for educational purposes as part of the CSE 220 curriculum. If you are a student currently enrolled in the course, please refer to your university's honor code and academic integrity guidelines before referring to or copying these implementations.
