import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models

# =========================
# LOAD DATASET
# =========================

datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

train = datagen.flow_from_directory(
    'dataset',
    target_size=(64,64),
    color_mode='grayscale',
    class_mode='categorical',
    subset='training'
)

val = datagen.flow_from_directory(
    'dataset',
    target_size=(64,64),
    color_mode='grayscale',
    class_mode='categorical',
    subset='validation'
)

# =========================
# BUILD CNN MODEL
# =========================

model = models.Sequential([
    layers.Conv2D(16, (3,3), activation='relu', input_shape=(64,64,1)),
    layers.MaxPooling2D(2,2),

    layers.Conv2D(32, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),

    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),

    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(3, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# =========================
# TRAIN MODEL
# =========================

model.fit(
    train,
    validation_data=val,
    epochs=10
)

# =========================
# SAVE MODEL
# =========================

model.save("radar_classifier.h5")

print("Training complete ✅")