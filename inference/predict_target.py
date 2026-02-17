import tensorflow as tf
import numpy as np
import cv2

from radar_simulator.rd_map_generator import generate_rd_map

# =========================
# LOAD TRAINED MODEL
# =========================
model = tf.keras.models.load_model("radar_classifier.h5")

# IMPORTANT: must match training class order
classes = ['drone', 'human', 'vehicle']


# =========================
# PREDICT FROM RADAR VALUES
# =========================
def predict_from_values(R, v, theta_deg):

    theta = np.radians(theta_deg)

    # Generate Range–Doppler map
    rd_map = generate_rd_map(R, v, theta)

    # Normalize
    rd_map = rd_map / rd_map.max()

    # Resize to CNN input size
    img = cv2.resize(rd_map, (64, 64))

    # Reshape for CNN
    img = img.reshape(1, 64, 64, 1)

    # Predict
    prediction = model.predict(img)

    index = np.argmax(prediction)

    print("\n===== RESULT =====")
    print("Predicted Target :", classes[index])
    print("Confidence       :", float(np.max(prediction)))

    return classes[index]


# =========================
# USER INPUT FUNCTION
# =========================
def predict_from_user():

    try:
        R = float(input("Enter target range (meters): "))
        v = float(input("Enter target velocity (m/s): "))
        theta = float(input("Enter target angle (degrees): "))
    except ValueError:
        print("\n❌ Invalid input! Please enter numbers.\n")
        return

    predict_from_values(R, v, theta)