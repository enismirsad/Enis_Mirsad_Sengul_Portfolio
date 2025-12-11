import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Dense, Flatten
from tensorflow.keras.callbacks import EarlyStopping # NEW: Import the EarlyStopping callback
import matplotlib.pyplot as plt

# --- 1. Load and Prepare the Data ---
# (Identical to baseline)
vocab_size = 10000 
(x_train_raw, y_train), (x_test_raw, y_test) = imdb.load_data(num_words=vocab_size)

maxlen = 250
x_train = pad_sequences(x_train_raw, padding='post', maxlen=maxlen)
x_test = pad_sequences(x_test_raw, padding='post', maxlen=maxlen)

print("Data loading and preprocessing complete.")

# --- 2. Build the "Baseline" Model (No L2, No Dropout) ---
# This is the original overfitting model.
model = Sequential()
model.add(Embedding(input_dim=vocab_size, 
                    output_dim=32, 
                    input_length=maxlen))
model.add(Flatten())
model.add(Dense(256, activation='relu'))
model.add(Dense(128, activation='relu'))
model.add(Dense(1, activation='sigmoid'))

# Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy', # Loss function for binary classification
              metrics=['accuracy'])

# Print a summary of the model architecture
model.summary()

# --- NEW: Define Early Stopping Callback ---
# We will monitor 'val_loss'. If it doesn't improve for 5 epochs ('patience=5'), 
# training will stop and the best weights (from the best epoch) will be restored.
early_stopping = EarlyStopping(monitor='val_loss', 
                               patience=5, 
                               restore_best_weights=True,
                               verbose=1)

# --- 3. Train the Model (with Early Stopping) ---

print("Starting model training (Baseline + Early Stopping)...")
# We set 30 epochs, but it will stop much earlier when val_loss stops improving.
history = model.fit(x_train, 
                    y_train,
                    epochs=30,
                    batch_size=128,
                    validation_split=0.2,
                    callbacks=[early_stopping]) # NEW: Pass the callback to the fit method
print("Model training complete.")

# --- 4. Plot the Results ---
# (Identical plotting code, updated titles)

history_dict = history.history

# Get loss and accuracy values
acc = history_dict['accuracy']
val_acc = history_dict['val_accuracy']
loss = history_dict['loss']
val_loss = history_dict['val_loss']

epochs = range(1, len(acc) + 1)

# Plot 1: Training and Validation Loss
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(epochs, loss, 'bo', label='Training loss') # 'bo' is for "blue dot"
plt.plot(epochs, val_loss, 'b', label='Validation loss') # 'b' is for "solid blue line"
plt.title('Training and validation loss (Baseline + Early Stop)')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()

# Plot 2: Training and Validation Accuracy
plt.subplot(1, 2, 2)
plt.plot(epochs, acc, 'bo', label='Training acc')
plt.plot(epochs, val_acc, 'b', label='Validation acc')
plt.title('Training and validation accuracy (Baseline + Early Stop)')
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()

# Show the plots in a new window
plt.show()

print("\n--- Model Evaluation on Test Data ---")
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f'Test Loss: {test_loss:.4f}')
print(f'Test Accuracy: {test_acc:.4f}')