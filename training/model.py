from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense

def build_model():

    model = Sequential([
        Conv2D(32,(3,3),activation='relu',input_shape=(64,64,1)),
        MaxPooling2D(),
        Conv2D(64,(3,3),activation='relu'),
        MaxPooling2D(),
        Flatten(),
        Dense(64,activation='relu'),
        Dense(3,activation='softmax')
    ])

    return model