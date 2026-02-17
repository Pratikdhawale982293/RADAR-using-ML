import numpy as np

def generate_signal(R, v, theta, radar_params):
    """
    Generate FMCW MIMO radar beat signal cube.

    Parameters:
    -----------
    R : float
        Target range (meters)

    v : float
        Target velocity (m/s)

    theta : float
        Target angle (radians)

    radar_params : dict
        Radar configuration parameters

    Returns:
    --------
    rx_data : ndarray
        Radar data cube (virtual_antennas × chirps × samples)
    """

    # ==============================
    # Extract radar parameters
    # ==============================
    c = radar_params["c"]
    fc = radar_params["fc"]
    B = radar_params["B"]
    Tc = radar_params["Tc"]
    S = B / Tc
    lambda_c = c / fc

    Ns = radar_params["Ns"]
    Nc = radar_params["Nc"]
    Nt = radar_params["Nt"]
    Nr = radar_params["Nr"]

    d = lambda_c / 2
    fs = Ns / Tc

    # ==============================
    # Derived parameters
    # ==============================
    tau = 2 * R / c                 # round trip delay
    fd = 2 * v / lambda_c           # Doppler frequency
    fb = S * tau                    # beat frequency

    # fast-time samples
    t = np.arange(Ns) / fs

    # radar cube
    Nva = Nt * Nr
    rx_data = np.zeros((Nva, Nc, Ns), dtype=complex)

    # ==============================
    # Signal generation (TDM-MIMO)
    # ==============================
    for tx in range(Nt):
        for rx in range(Nr):

            va_index = tx * Nr + rx

            # virtual antenna position
            virtual_pos = tx * (Nr * d) + rx * d

            # spatial phase (angle info)
            spatial_phase = 2 * np.pi * virtual_pos * np.sin(theta) / lambda_c

            for chirp in range(Nc):

                slow_time = chirp * Tc

                # beat signal model
                beat_signal = np.exp(
                    1j * 2 * np.pi * (
                        (fb + fd) * t -      # fast-time (range + Doppler)
                        fd * slow_time       # slow-time Doppler phase
                    )
                )

                rx_data[va_index, chirp, :] = beat_signal * np.exp(1j * spatial_phase)

    return rx_data