# Digital Signal Processing Application

## Overview
This repository implements digital signal processing techniques on noisy sensor data using Python, NumPy, SciPy, and Matplotlib.

## Filtering Techniques
- **Low-Pass Butterworth Filter**: A recursive linear filter designed to have a frequency response as flat as possible in the passband. Effective at removing high-frequency noise while introducing controlled phase delay.
- **Moving Average Filter**: A non-recursive Finite Impulse Response (FIR) filter that smooths data by averaging points over a sliding window. Simple and fast, but introduces signal lag and attenuation of sharp peaks.
