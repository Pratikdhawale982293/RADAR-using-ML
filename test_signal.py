from radar_simulator.signal_generation import generate_signal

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

rx = generate_signal(50, 10, 20*3.14/180, radar_params)

print("Radar cube shape:", rx.shape)