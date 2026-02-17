import numpy as np
from radar_simulator.signal_generation import generate_signal

def generate_rd_map(R, v, theta):
    radar_params = {
        "c": 3e8,
        "fc": 77e9,
        "B": 1e9,
        "Tc": 50e-6,
        "Ns": 256,
        "Nc": 64,
        "Nt": 4,
        "Nr": 4
    }

    rx_data = generate_signal(R, v, theta, radar_params)

    # RANGE FFT
    range_fft = np.fft.fft(rx_data, axis=2)
    range_fft = range_fft[:, :, :radar_params["Ns"]//2]

    # DOPPLER FFT
    doppler_fft = np.fft.fftshift(
        np.fft.fft(range_fft, axis=1),
        axes=1
    )

    # combine antennas
    rd_map = np.abs(doppler_fft).mean(axis=0)

    return rd_map