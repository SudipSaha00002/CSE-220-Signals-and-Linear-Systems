import numpy as np
import scipy.io.wavfile as wavfile
import matplotlib.pyplot as plt

# Step 1: Load the audio file
sample_rate, data = wavfile.read('buzzjc.wav')
if data.dtype == np.int16:
    data = data.astype(np.float32) / 32767.0
elif data.dtype == np.int32:
    data = data.astype(np.float32) / 2147483647.0
data = data / np.max(np.abs(data))  # Normalize to -1 to 1

# If stereo, convert to mono by averaging channels
if len(data.shape) > 1:
    data = data.mean(axis=1)

# Step 1.1: Plot the original audio signal in the time domain
plt.figure(figsize=(12, 4))
time = np.linspace(0, len(data) / sample_rate, num=len(data))
plt.plot(time, data)
plt.title("Original Audio Signal (Time Domain)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.show()

# Set parameters for interval sampling and FT
interval_step = 1  # Adjust for sampling every 'interval_step' data points  
data_sampled = data[::interval_step]
max_time = len(data_sampled) / (sample_rate / interval_step)
sampled_times = np.linspace(0, max_time, num=len(data_sampled))

max_freq = sample_rate / (2 * interval_step)
num_freqs = len(data_sampled)
frequencies = np.linspace(0, max_freq, num=num_freqs)

# Step 2: Apply Fourier Transform using trapezoidal integration
def fourier_transform(signal, frequencies, sampled_times):
    ft_real = np.zeros_like(frequencies, dtype=float)
    ft_imag = np.zeros_like(frequencies, dtype=float)
    
    for i, freq in enumerate(frequencies):
        complex_exp_real = np.cos(2 * np.pi * freq * sampled_times)
        complex_exp_imag = -np.sin(2 * np.pi * freq * sampled_times)
        
        integrand_real = signal * complex_exp_real
        integrand_imag = signal * complex_exp_imag
        
        ft_real[i] = np.trapz(integrand_real, sampled_times)
        ft_imag[i] = np.trapz(integrand_imag, sampled_times)
    
    return np.array([ft_real, ft_imag])

# Apply FT with trapezoidal integration
ft_data = fourier_transform(data_sampled, frequencies, sampled_times)

# Step 2.1: Visualize the frequency spectrum
plt.figure(figsize=(12, 6))
spectrum_magnitude = np.sqrt(ft_data[0]**2 + ft_data[1]**2)
plt.plot(frequencies, spectrum_magnitude)
plt.title("Frequency Spectrum of the Audio Signal (Custom FT with Trapezoidal Integration)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()

# More robust filtering approach
# Use percentile-based thresholding instead of fixed value
threshold = np.percentile(spectrum_magnitude, 10)  # Remove bottom 10% of frequencies
filtered_ft_data = np.copy(ft_data)
mask = spectrum_magnitude <= threshold
filtered_ft_data[0][mask] = 0
filtered_ft_data[1][mask] = 0

# Step 3.1: Visualize the filtered frequency spectrum
plt.figure(figsize=(12, 6))
filtered_spectrum_magnitude = np.sqrt(filtered_ft_data[0]**2 + filtered_ft_data[1]**2)
plt.plot(frequencies, filtered_spectrum_magnitude)
plt.title("Filtered Frequency Spectrum (Unwanted Frequencies Removed)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()

# Step 4: Apply Inverse Fourier Transform using trapezoidal integration
def inverse_fourier_transform(ft_signal, frequencies, sampled_times):
    reconstructed_signal = np.zeros(len(sampled_times))
    for i, t in enumerate(sampled_times):
        cos_term = np.cos(2 * np.pi * frequencies * t)
        sin_term = np.sin(2 * np.pi * frequencies * t)
        
        # Apply trapezoidal integration
        reconstructed_signal[i] = np.trapz(
            ft_signal[0] * cos_term - ft_signal[1] * sin_term, 
            frequencies
        )
    return reconstructed_signal

# Step 4.1: Reconstruct the signal using IFT
filtered_data = inverse_fourier_transform(filtered_ft_data, frequencies, sampled_times)
filtered_data = filtered_data / np.max(np.abs(filtered_data))

# Step 4.2: Plot the reconstructed audio signal
plt.figure(figsize=(12, 4))
plt.plot(sampled_times, filtered_data)
plt.title("Reconstructed (Denoised) Audio Signal (Time Domain)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.show()

# Step 5: Normalize and save the denoised audio
filtered_data_normalized = np.int16(filtered_data / np.max(np.abs(filtered_data)) * 32767)  # Convert to int16 format for WAV
wavfile.write('denoised_audio.wav', sample_rate, filtered_data_normalized)

print("Denoised audio saved as 'denoised_audio.wav'")