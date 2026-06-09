import numpy as np
import matplotlib.pyplot as plt
import time
import math
def generate_random_signal(n):
    return np.random.randn(n) + 1j * np.random.randn(n)
def dft(signal):
    N = len(signal)
    dft = np.zeros(N, dtype=complex)
    for k in range(N):
        real_sum = 0.0
        imag_sum = 0.0
        for n in range(N):
            angle = -2 * math.pi * k * n / N
            real_sum += signal[n].real * math.cos(angle) - signal[n].imag * math.sin(angle)
            imag_sum += signal[n].real * math.sin(angle) + signal[n].imag * math.cos(angle)
        dft[k] = complex(real_sum, imag_sum)
    
    return dft

def idft(dft_signal):
    N = len(dft_signal)
    idft = np.zeros(N, dtype=complex)
    for n in range(N):
        real_sum = 0.0
        imag_sum = 0.0
        for k in range(N):
            angle = 2 * math.pi * k * n / N
            real_sum += dft_signal[k].real * math.cos(angle) - dft_signal[k].imag * math.sin(angle)
            imag_sum += dft_signal[k].real * math.sin(angle) + dft_signal[k].imag * math.cos(angle)
        idft[n] = complex(real_sum / N, imag_sum / N)
    
    return idft
def fft(signal):
    N = len(signal)
    
    if N <= 1:
        return signal
    even =fft(signal[0::2])
    odd =fft(signal[1::2])
    
    result = [0] * N
    for k in range(N // 2):
        angle = -2 * math.pi * k / N
        w_real = math.cos(angle)
        w_imag = math.sin(angle)
        
        odd_real = odd[k].real
        odd_imag = odd[k].imag
        
        t_real = w_real * odd_real - w_imag * odd_imag
        t_imag = w_real * odd_imag + w_imag * odd_real
        
        result[k] = complex(even[k].real + t_real, even[k].imag + t_imag)
        result[k + N // 2] = complex(even[k].real - t_real, even[k].imag - t_imag)
    
    return result



def ifft(dft_signal):
    N = len(dft_signal)
    
    # Conjugate the signal IFFT
    conjugate_signal = np.conj(dft_signal)
    # Compute FFT of conjugate
    fft_conjugate = fft(conjugate_signal)
    ifft_signal = np.conj(fft_conjugate) / N
    
    return ifft_signal

def measure_performance():
    signal_sizes = [2**k for k in range(2, 11)]  
    
    dft_times = []
    fft_times = []
    idft_times = []
    ifft_times = []
    
    num_runs = 10  
    
    for n in signal_sizes:
        dft_run_times = []
        fft_run_times = []
        idft_run_times = []
        ifft_run_times = []
        
        for _ in range(num_runs):
            signal = generate_random_signal(n)
            start = time.time()
            dft_result =dft(signal)
            dft_run_times.append(time.time() - start)
            
            start = time.time()
            fft_result = fft(signal)
            fft_run_times.append(time.time() - start)
            
            start = time.time()
            idft_result =idft(dft_result)
            idft_run_times.append(time.time() - start)

            start = time.time()
            ifft_result =ifft(fft_result)
            ifft_run_times.append(time.time() - start)
        
        dft_times.append(np.mean(dft_run_times))
        fft_times.append(np.mean(fft_run_times))
        idft_times.append(np.mean(idft_run_times))
        ifft_times.append(np.mean(ifft_run_times))
    
    return signal_sizes, dft_times, fft_times, idft_times, ifft_times

def plot_performance_comparison():
    signal_sizes, dft_times, fft_times, idft_times, ifft_times = measure_performance()
    
    plt.figure(figsize=(10, 6))

    plt.plot(signal_sizes, dft_times, 'r-o', label='DFT', linewidth=2)
    plt.plot(signal_sizes, fft_times, 'b-o', label='FFT', linewidth=2)
    plt.plot(signal_sizes, idft_times, 'g-o', label='IDFT', linewidth=2)
    plt.plot(signal_sizes, ifft_times, 'm-o', label='IFFT', linewidth=2)
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Signal Size (n)', fontsize=12)
    plt.ylabel('Execution Time (seconds)', fontsize=12)
    plt.title('Performance Comparison: DFT, FFT, IDFT, and IFFT', fontsize=14)
    plt.legend()
    plt.tight_layout()
    plt.show()
if __name__ == "__main__":
    plot_performance_comparison()