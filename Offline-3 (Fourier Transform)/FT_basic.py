import numpy as np
import matplotlib.pyplot as plt



# Define the interval and function and generate appropriate x values and y values
def parabolic_function(x):
    return np.where(np.abs(x) <= 2, x**2, 0)

def triangular_function(x):
    return np.where(np.abs(x) <= 2, 1 - np.abs(x)/2, 0)

def sawtooth_function(x):
    return np.where(np.abs(x) <= 2, x+2, 0)

def rectangular_function(x):
    return np.where(np.abs(x) <= 2, 1, 0)


x_values = np.linspace(-5, 5, 1000)

frequency_ranges = [
    (-1, 1, "Range [-1, 1]"),
    (-2, 2, "Range [-2, 2]"),
    (-5, 5, "Range [-5, 5]")
]

functions = [
    ("y=x^2", parabolic_function),
    ("Triangular", triangular_function),
    ("Sawtooth", sawtooth_function),
    ("Rectangular", rectangular_function)
]
# Fourier Transform 
def fourier_transform(signal, frequencies, sampled_times):
    num_freqs = len(frequencies)
    ft_result_real = np.zeros(num_freqs)
    ft_result_imag = np.zeros(num_freqs)

    # Store the fourier transform results for each frequency. Handle the real and imaginary parts separately
    # use trapezoidal integration to calculate the real and imaginary parts of the FT
    
    for i, freq in enumerate(frequencies):
        # Calculate real part using cosine
        # real_integrand = signal * np.cos(2 * np.pi * freq * sampled_times)
        ft_result_real[i] = np.trapz(signal * np.cos(2 * np.pi * freq * sampled_times), sampled_times)
        
        # Calculate imaginary part using sine
        # imag_integrand = signal * np.sin(2 * np.pi * freq * sampled_times)
        ft_result_imag[i] = -np.trapz(signal * np.sin(2 * np.pi * freq * sampled_times), sampled_times)
    
    return ft_result_real, ft_result_imag

# Inverse Fourier Transform 
def inverse_fourier_transform(ft_signal, frequencies, sampled_times):
    n = len(sampled_times)
    reconstructed_signal = np.zeros(n)
    # Reconstruct the signal by summing over all frequencies for each time in sampled_times.
    # use trapezoidal integration to calculate the real part
    # You have to return only the real part of the reconstructed signal
    ft_real, ft_imag = ft_signal
    
    for i, t in enumerate(sampled_times):
        real = ft_real * np.cos(2 * np.pi * frequencies * t) -ft_imag * np.sin(2 * np.pi * frequencies * t)
        reconstructed_signal[i] = np.trapz(real, frequencies)
    
    return reconstructed_signal

for func_name, func in functions:

    y_values = func(x_values)
    
    plt.figure(figsize=(12, 4))
    plt.plot(x_values, y_values, label=f"Original {func_name}")
    plt.title(f"Original {func_name} Function")
    plt.xlabel("x")
    plt.ylabel("y")
    # plt.grid(True)
    plt.legend()
    plt.show()

    for freq_min, freq_max, range_label in frequency_ranges:
        # Define the sampled times and frequencies
        sampled_times = x_values
        frequencies = np.linspace(freq_min, freq_max, 1000)
        # Apply FT to the sampled data
        ft_data = fourier_transform(y_values, frequencies,sampled_times)
        
        #  plot the FT data
        plt.figure(figsize=(12, 6))
        plt.plot(frequencies, np.sqrt(ft_data[0]**2 + ft_data[1]**2))
        plt.title(f"Frequency Spectrum of {func_name} Function\n{range_label}")
        plt.xlabel("Frequency (Hz)")
        plt.ylabel("Magnitude")
        # plt.grid(True)
        plt.show()
        
        # Reconstruct the signal from the FT data
        reconstructed_y_values = inverse_fourier_transform(ft_data, frequencies, x_values)
        # Plot the original and reconstructed functions for comparison
        plt.figure(figsize=(12, 4))
        plt.plot(x_values, y_values, label=f"Original {func_name}", color="blue")
        plt.plot(x_values, reconstructed_y_values, label=f"Reconstructed {func_name}\n{range_label}", color="red", linestyle="--")
        plt.title(f"Original vs Reconstructed {func_name} Function\n{range_label}")
        plt.xlabel("x")
        plt.ylabel("y")
        # plt.grid(True)
        plt.legend()
        plt.show()

