import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from radar_simulator.rd_map_generator import generate_rd_map
import matplotlib.pyplot as plt

rd = generate_rd_map(50, 15, 20*3.14/180)

plt.imshow(rd, aspect='auto')
plt.title("Range-Doppler Map")
plt.colorbar()
plt.show()