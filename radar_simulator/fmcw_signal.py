c = 3e8
fc = 77e9
B = 1e9
Tc = 50e-6
S = B / Tc
lambda_c = c / fc

def get_radar_constants():
    return c, fc, B, Tc, S, lambda_c