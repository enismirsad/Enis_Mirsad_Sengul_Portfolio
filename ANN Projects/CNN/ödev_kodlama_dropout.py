import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Dense, Flatten, Dropout # NEW: Import the Dropout layer
import matplotlib.pyplot as plt

# --- 1. Load and Prepare the Data ---
# (This section is identical to the baseline)

# Load the IMDB dataset, only keeping the top 10,000 most frequent words
# Other words are marked as 'unknown'
vocab_size = 10000 
(x_train_raw, y_train), (x_test_raw, y_test) = imdb.load_data(num_words=vocab_size)

# Each review has a different length. We must pad them to be the same size.
# We'll set a maximum review length of 250 words.
maxlen = 250
x_train = pad_sequences(x_train_raw, padding='post', maxlen=maxlen)
x_test = pad_sequences(x_test_raw, padding='post', maxlen=maxlen)

print("Data loading and preprocessing complete.")

# --- 2. Build the Dropout-Regularized Model ---
# We will add Dropout layers to prevent the model from memorizing.

model = Sequential()

# Embedding Layer: Turns word indices (integers) into dense vectors of fixed size.
model.add(Embedding(input_dim=vocab_size, 
                    output_dim=32, 
                    input_length=maxlen))

# Flatten Layer: Converts the 2D output of Embedding (maxlen, 32) into a 1D vector.
model.add(Flatten())

# Hidden Layer 1: A very large Dense layer.
model.add(Dense(256, activation='relu'))
model.add(Dropout(0.5)) # NEW: Added a Dropout layer. 50% of the neurons will be 'turned off'
                        # randomly during training to prevent co-adaptation (memorizing).

# Hidden Layer 2: Another large Dense layer.
model.add(Dense(128, activation='relu'))
model.add(Dropout(0.5)) # NEW: Added another Dropout layer for further regularization.

# Output Layer: A single neuron with a sigmoid function for binary classification (0 or 1).
model.add(Dense(1, activation='sigmoid'))

# Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy', # Loss function for binary classification
              metrics=['accuracy'])

# Print a summary of the new model architecture
model.summary()


# --- 3. Train the Model ---
# (This section is identical to the baseline)

print("Starting model training...")
# We will use 20% of the training data as validation data to monitor overfitting.
history = model.fit(x_train, 
                    y_train,
                    epochs=30,
                    batch_size=128,
                    validation_split=0.2) # We need validation data to see overfitting
print("Model training complete.")

# --- 4. Plot the Results ---
# (This section is identical to the baseline)
# We will now observe if the overfitting is reduced.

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
plt.title('Training and validation loss (with Dropout)')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()

# Plot 2: Training and Validation Accuracy
plt.subplot(1, 2, 2)
plt.plot(epochs, acc, 'bo', label='Training acc')
plt.plot(epochs, val_acc, 'b', label='Validation acc')
plt.title('Training and validation accuracy (with Dropout)')
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()

# Show the plots in a new window
plt.show()

print("\n--- Model Evaluation on Test Data ---")
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f'Test Loss: {test_loss:.4f}')
print(f'Test Accuracy: {test_acc:.4f}')