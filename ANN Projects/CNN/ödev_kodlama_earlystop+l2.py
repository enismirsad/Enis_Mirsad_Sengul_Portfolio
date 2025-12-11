import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Dense, Flatten
from tensorflow.keras.regularizers import l2
from tensorflow.keras.callbacks import EarlyStopping # NEW: Import EarlyStopping callback
import matplotlib.pyplot as plt

# --- 1. Load and Prepare the Data ---
# (Identical to baseline)

vocab_size = 10000 
(x_train_raw, y_train), (x_test_raw, y_test) = imdb.load_data(num_words=vocab_size)

maxlen = 250
x_train = pad_sequences(x_train_raw, padding='post', maxlen=maxlen)
x_test = pad_sequences(x_test_raw, padding='post', maxlen=maxlen)

print("Data loading and preprocessing complete.")

# --- 2. Build the Model (L2 + Early Stopping) ---
# We are keeping L2 because it worked well, and adding Early Stopping on top of it.

model = Sequential()
model.add(Embedding(input_dim=vocab_size, output_dim=32, input_length=maxlen))
model.add(Flatten())
model.add(Dense(256, activation='relu', kernel_regularizer=l2(0.001)))
model.add(Dense(128, activation='relu', kernel_regularizer=l2(0.001)))
model.add(Dense(1, activation='sigmoid'))

model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

model.summary()

# --- NEW: Define Early Stopping Callback ---
# This "callback" will monitor the 'val_loss' during training.
# If 'val_loss' doesn't improve for 'patience=3' epochs, training will stop.
# restore_best_weights=True ensures we keep the best model, not the last one.
early_stopping = EarlyStopping(monitor='val_loss', 
                               patience=7, 
                               restore_best_weights=True,
                               verbose=1) 

# --- 3. Train the Model with Early Stopping ---

print("Starting model training with Early Stopping...")
# Notice the new 'callbacks' parameter in model.fit()
history = model.fit(x_train, 
                    y_train,
                    epochs=30, # We still set 30, but it will likely stop much earlier.
                    batch_size=128,
                    validation_split=0.2,
                    callbacks=[early_stopping]) # NEW: Add the callback here
print("Model training complete.")

# --- 4. Plot the Results ---
# (Identical plotting code, updated titles)

history_dict = history.history
acc = history_dict['accuracy']
val_acc = history_dict['val_accuracy']
loss = history_dict['loss']
val_loss = history_dict['val_loss']

epochs = range(1, len(acc) + 1)

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(epochs, loss, 'bo', label='Training loss')
plt.plot(epochs, val_loss, 'b', label='Validation loss')
plt.title('Training and validation loss (L2 + Early Stopping)')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(epochs, acc, 'bo', label='Training acc')
plt.plot(epochs, val_acc, 'b', label='Validation acc')
plt.title('Training and validation accuracy (L2 + Early Stopping)')
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()

plt.show()

print("\n--- Model Evaluation on Test Data ---")
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f'Test Loss: {test_loss:.4f}')
print(f'Test Accuracy: {test_acc:.4f}')