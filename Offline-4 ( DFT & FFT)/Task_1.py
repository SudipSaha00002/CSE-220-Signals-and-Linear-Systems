import numpy as np
import matplotlib.pyplot as plt
import math

n = 50  
samples = np.arange(n) 
sampling_rate = 100 
wave_velocity = 8000 
#use this function to generate signal_A and signal_B with a random shift

def generate_signals(frequency=5):
    noise_freqs = [15, 30, 45]  # Default noise frequencies in Hz
    amplitudes = [0.5, 0.3, 0.1]  # Default noise amplitudes
    noise_freqs2 = [10, 20, 40] 
    amplitudes2 = [0.3, 0.2, 0.1]

     # Discrete sample indices
    dt = 1 / sampling_rate  # Sampling interval in seconds
    time = samples * dt  # Time points corresponding to each sample

    # Original clean signal (sinusoidal)
    original_signal = np.sin(2 * np.pi * frequency * time)

    # Adding noise
    noise_for_signal_A = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs, amplitudes))
    noise_for_signal_B = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs2, amplitudes2))
    signal_A = original_signal + noise_for_signal_A 
    noisy_signal_B = signal_A + noise_for_signal_B

    # Applying random shift
    shift_samples = np.random.randint(-n // 2, n // 2)  # Random shift
    print(f"Shift Samples: {shift_samples}")
    signal_B = np.roll(noisy_signal_B, shift_samples)
    
    return signal_A, signal_B, shift_samples

def dft(x):
    N = len(x)
    X = [0] * N 
    for k in range(N):
        real_part, imag_part = 0, 0  
        for n in range(N):
            angle = 2 * math.pi * k * n / N
            real_part += x[n] * math.cos(angle)
            imag_part -= x[n] * math.sin(angle)
        X[k] = complex(real_part, imag_part)
    return X


def idft(X):
    N = len(X)
    x = [0] * N 
    for n in range(N):
        real_part = 0 
        for k in range(N):
            angle = 2 * math.pi * k * n / N
            real_part += X[k].real * math.cos(angle) - X[k].imag * math.sin(angle)
        x[n] = real_part / N
    return x


def cross_correlation(a, b):
    dft_a = dft(a)
    dft_b = dft(b)
    
    # complex conjugate of DFT of b
    dft_b_conj = [complex(i.real, -i.imag) for i in dft_b]
    
    # Multiplying DFT of A with complex conjugate of DFT of B
    cross_freq = [dft_a[k] * dft_b_conj[k] for k in range(len(dft_a))]
    
    #IDFT of the result
    crossCo = idft(cross_freq)
    
    return crossCo

def plot_signal_A(signal_a):
    plt.figure(figsize=(10, 5))
    plt.stem(samples, signal_a, linefmt='b-', markerfmt='bo')  
    plt.title('Signal A(Station A)')
    plt.xlabel('Sample index')
    plt.ylabel('Amplitude')
    plt.show()

def plot_spectrum_A(dft_a):
    plt.figure(figsize=(10, 5))
    plt.stem(samples, [abs(x) for x in dft_a], linefmt='b-', markerfmt='bo')
    plt.title('Frequency Spectrum of Signal A')
    plt.xlabel('Sample Index')
    plt.ylabel('Magnitude')
    plt.show()

def plot_signal_B(signal_b):
    plt.figure(figsize=(10, 5))
    plt.stem(samples, signal_b, linefmt='r-', markerfmt='ro')
    plt.title('Signal B(Station B)')
    plt.xlabel('Sample index')
    plt.ylabel('Amplitude')
    plt.show()

def plot_spectrum_B(dft_b):
    plt.figure(figsize=(10, 5))
    plt.stem(samples, [abs(x) for x in dft_b], linefmt='r-', markerfmt='ro')
    plt.title('Frequency Spectrum of Signal B')
    plt.xlabel('Sample Index')
    plt.ylabel('Magnitude')
    plt.show()

def plot_cross_correlation(cross_corr):
    plt.figure(figsize=(10, 5))
    plt.stem(range(-n//2, n//2), cross_corr[n//2:] + cross_corr[:n//2], linefmt='g-', markerfmt='go')
    plt.title('DFT-Based Cross-Correlation')
    plt.xlabel('Lag (samples)')
    plt.ylabel('Correlation')
    plt.show()

def main():

    signal_A, signal_B, found_shift = generate_signals()

    dft_A = dft(signal_A)
    dft_B = dft(signal_B)

    cross_corr = cross_correlation(signal_A, signal_B)
    
    detected_shift = cross_corr.index(max(cross_corr)) - n // 2

    distance = abs(detected_shift) * (1 / sampling_rate) * wave_velocity

    print(f"Found Shifted samples: {found_shift}")
    print(f"Detected Shift samples: {detected_shift}")
    print(f"Estimated Distance (m): {distance:.2f}")

    plot_signal_A(signal_A)
    plot_spectrum_A(dft_A)
    plot_signal_B(signal_B)
    plot_spectrum_B(dft_B)
    plot_cross_correlation(cross_corr)

if __name__ == "__main__":
    main()