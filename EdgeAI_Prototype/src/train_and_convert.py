# 1. Setup and Import Libraries
import tensorflow as tf
from tensorflow.keras.datasets import cifar10
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import numpy as np

# 2. Load and Preprocess Dataset (Using CIFAR-10 as a stand-in for a custom image dataset)
print("Loading and preprocessing data...")
(x_train, y_train), (x_test, y_test) = cifar10.load_data()

# Normalize pixel values to be between 0 and 1
x_train = x_train.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0

# Select a small subset for quick training/testing simulating a lightweight edge use-case
x_train_lite = x_train[:5000]
y_train_lite = y_train[:5000]
x_test_lite = x_test[:1000]
y_test_lite = y_test[:1000]

# 3. Define and Train a Lightweight CNN Model
print("Defining and training lightweight CNN...")
model = Sequential([
    # Small number of filters and shallow depth for a lightweight model
    Conv2D(16, (3, 3), activation='relu', input_shape=(32, 32, 3)),
    MaxPooling2D((2, 2)),
    Conv2D(32, (3, 3), activation='relu'),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(64, activation='relu'),
    Dropout(0.5),
    Dense(10, activation='softmax') # 10 classes in CIFAR-10
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# Train the model quickly
history = model.fit(x_train_lite, y_train_lite,
                    epochs=5,
                    validation_data=(x_test_lite, y_test_lite),
                    verbose=0) # Use verbose=1 to see training output

# 4. Evaluate the Keras Model (Baseline Accuracy)
loss, acc = model.evaluate(x_test_lite, y_test_lite, verbose=0)
print(f"\n✅ Keras Model (Baseline) Accuracy: {acc:.4f}")

# 5. Convert Keras Model to TensorFlow Lite
print("\nConverting Keras model to TensorFlow Lite (TFLite)...")
# Initialize the TFLite converter
converter = tf.lite.TFLiteConverter.from_keras_model(model)

# Set optimization flag (Post-training integer quantization for best Edge performance)
# Note: For simplicity, we use the default dynamic range quantization here.
# For full integer quantization, a representative dataset is needed.
converter.optimizations = [tf.lite.Optimize.DEFAULT] 

tflite_model = converter.convert()

# Save the TFLite model to disk
tflite_model_path = 'model_lite.tflite'
with open(tflite_model_path, 'wb') as f:
    f.write(tflite_model)
print(f"✅ TFLite model saved successfully to: {tflite_model_path}")

# 6. Test the TFLite Model
print("\nTesting TFLite model on the test dataset...")
# Load the TFLite model and allocate tensors
interpreter = tf.lite.Interpreter(model_content=tflite_model)
interpreter.allocate_tensors()

# Get input and output details
input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()
input_shape = input_details[0]['shape']

# Run inference on a sample subset (100 samples)
test_samples = x_test_lite[:100]
true_labels = y_test_lite[:100].flatten()
tflite_predictions = []

for i, test_image in enumerate(test_samples):
    # TFLite input requires specific data type (float32 here)
    input_data = np.expand_dims(test_image, axis=0).astype(np.float32)
    interpreter.set_tensor(input_details[0]['index'], input_data)
    interpreter.invoke()
    output_data = interpreter.get_tensor(output_details[0]['index'])
    # Get the predicted class index
    predicted_class = np.argmax(output_data[0])
    tflite_predictions.append(predicted_class)

# Calculate TFLite accuracy
tflite_predictions = np.array(tflite_predictions)
tflite_accuracy = np.sum(tflite_predictions == true_labels) / len(true_labels)
print(f"✅ TFLite Model Accuracy on 100 samples: {tflite_accuracy:.4f}")

# Optional: Print file sizes for comparison
keras_size = model.count_params()
tflite_size = len(tflite_model) / 1024 # KB
print(f"\nModel Size Comparison:")
print(f"Keras Model Parameters: {keras_size}")
print(f"TFLite Model Size: {tflite_size:.2f} KB")