import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from radar_simulator.rd_map_generator import generate_rd_map
import numpy as np
import matplotlib.pyplot as plt
import os

classes = ['human','vehicle','drone']

for cls in classes:
    os.makedirs(f"dataset/{cls}", exist_ok=True)

for i in range(500):

    R = np.random.uniform(10,80)
    theta = np.random.uniform(-40,40)*np.pi/180

    cls = np.random.choice(classes)

    if cls == 'human':
        v = np.random.uniform(0.5,2)
    elif cls == 'vehicle':
        v = np.random.uniform(10,25)
    else:
        v = np.random.uniform(3,8)

    rd_map = generate_rd_map(R,v,theta)

    rd_map = rd_map / np.max(rd_map)

    plt.imsave(f"dataset/{cls}/{i}.png", rd_map, cmap='gray')