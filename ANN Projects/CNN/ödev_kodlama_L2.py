import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Dense, Flatten
from tensorflow.keras.regularizers import l2 # NEW: Import the L2 regularizer
import matplotlib.pyplot as plt

# --- 1. Load and Prepare the Data ---
# (Identical to baseline)

vocab_size = 10000 
(x_train_raw, y_train), (x_test_raw, y_test) = imdb.load_data(num_words=vocab_size)

maxlen = 250
x_train = pad_sequences(x_train_raw, padding='post', maxlen=maxlen)
x_test = pad_sequences(x_test_raw, padding='post', maxlen=maxlen)

print("Data loading and preprocessing complete.")

# --- 2. Build the L2-Regularized Model ---
# We will add L2 regularization to the Dense layers to penalize large weights.

model = Sequential()

model.add(Embedding(input_dim=vocab_size, 
                    output_dim=32, 
                    input_length=maxlen))

model.add(Flatten())

# Hidden Layer 1 with L2 Regularization
model.add(Dense(256, 
                activation='relu',
                kernel_regularizer=l2(0.001))) # NEW: Added L2 regularization with a factor of 0.001.
                                               # This will add a penalty to the loss function based on the
                                               # size of the weights in this layer.

# Hidden Layer 2 with L2 Regularization
model.add(Dense(128, 
                activation='relu',
                kernel_regularizer=l2(0.001))) # NEW: Added L2 regularization here as well.

model.add(Dense(1, activation='sigmoid'))

# Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

model.summary()


# --- 3. Train the Model ---
# (Identical to baseline)

print("Starting model training...")
history = model.fit(x_train, 
                    y_train,
                    epochs=30,
                    batch_size=128,
                    validation_split=0.2)
print("Model training complete.")

# --- 4. Plot the Results ---
# (Identical to baseline, but titles updated)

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
plt.title('Training and validation loss (with L2)') # Updated title
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(epochs, acc, 'bo', label='Training acc')
plt.plot(epochs, val_acc, 'b', label='Validation acc')
plt.title('Training and validation accuracy (with L2)') # Updated title
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()

plt.show()

print("\n--- Model Evaluation on Test Data ---")
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f'Test Loss: {test_loss:.4f}')
print(f'Test Accuracy: {test_acc:.4f}')