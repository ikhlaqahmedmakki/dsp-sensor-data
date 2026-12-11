import numpy as np
import scipy.signal as signal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

def generate_dsp_analysis():
    os.makedirs("images", exist_ok=True)
    
    # Generate time base
    fs = 500.0  # Sample rate
    t = np.linspace(0, 1.0, int(fs), endpoint=False)
    
    # Generate clean sine wave + high frequency noise
    clean_signal = np.sin(2 * np.pi * 5 * t)
    noise = np.random.normal(0, 0.5, clean_signal.shape)
    raw_signal = clean_signal + noise
    
    # Apply Low-Pass Butterworth filter
    b, a = signal.butter(4, 0.1, btype='low', analog=False)
    butter_signal = signal.lfilter(b, a, raw_signal)
    
    # Apply Moving Average filter
    window_size = 11
    ma_weights = np.repeat(1.0, window_size) / window_size
    ma_signal = np.convolve(raw_signal, ma_weights, mode='same')
    
    # Plot results
    plt.figure(figsize=(12, 6))
    plt.plot(t, raw_signal, label='Raw Noisy Signal', color='gray', alpha=0.7)
    plt.plot(t, butter_signal, label='Butterworth Low-Pass Filter', color='r', linewidth=2)
    plt.plot(t, ma_signal, label='Moving Average Filter', color='b', linewidth=2)
    plt.title("Digital Signal Processing: Sensor Filtering Comparison")
    plt.xlabel("Time [seconds]")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.grid(True)
    plt.savefig("images/dsp_filter_comparison.png")
    plt.close()

if __name__ == "__main__":
    generate_dsp_analysis()
    print("DSP analysis plot generated successfully.")
