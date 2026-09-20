import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, Flatten, Dropout
from tensorflow.keras.models import Model
import tensorflow as tf

# --- Define Paths and Constants ---
# Use the path to your combined image folder
data_dir = r'C:\Users\kunde\Downloads\Skin\HAM10000_images_combined'
# Path to your metadata file
metadata_path = r'C:\Users\kunde\Downloads\Skin\HAM10000_metadata.csv'

# Define image dimensions
IMG_WIDTH, IMG_HEIGHT = 128, 128
BATCH_SIZE = 32

# --- Load and Prepare Data ---
df = pd.read_csv(metadata_path)

# Create a full path column for each image
df['image_path'] = df['image_id'].apply(lambda x: os.path.join(data_dir, x + '.jpg'))

# Filter out any images that might be missing (a good practice)
df = df[df['image_path'].apply(os.path.exists)]

# --- Split Data ---
# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    df['image_path'], 
    df['dx'], 
    test_size=0.2, 
    random_state=42, 
    stratify=df['dx']
)

# --- Create Data Generators with Augmentation ---
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

test_datagen = ImageDataGenerator(rescale=1./255)

train_generator = train_datagen.flow_from_dataframe(
    dataframe=pd.DataFrame({'image_path': X_train, 'dx': y_train}),
    x_col='image_path',
    y_col='dx',
    target_size=(IMG_WIDTH, IMG_HEIGHT),
    batch_size=BATCH_SIZE,
    class_mode='categorical'
)

test_generator = test_datagen.flow_from_dataframe(
    dataframe=pd.DataFrame({'image_path': X_test, 'dx': y_test}),
    x_col='image_path',
    y_col='dx',
    target_size=(IMG_WIDTH, IMG_HEIGHT),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

# Get the class labels from the generator
class_labels = list(train_generator.class_indices.keys())
print("Found", len(class_labels), "classes:", class_labels)

# --- Build the Model (Transfer Learning) ---
base_model = MobileNetV2(
    input_shape=(IMG_WIDTH, IMG_HEIGHT, 3),
    include_top=False,
    weights='imagenet'
)

# Freeze the layers of the base model
base_model.trainable = False

# Add new custom layers for your specific task
x = base_model.output
x = Flatten()(x)
x = Dense(512, activation='relu')(x)
x = Dropout(0.5)(x)
predictions = Dense(len(class_labels), activation='softmax')(x)
model = Model(inputs=base_model.input, outputs=predictions)

# --- Compile and Train the Model ---
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

print(model.summary())

history = model.fit(
    train_generator,
    epochs=10,
    validation_data=test_generator
)

# --- Save the Trained Model ---
model.save('skin_condition_model.h5')
print("\nModel saved as skin_condition_model.h5")