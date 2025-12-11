import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Dense, Flatten
import matplotlib.pyplot as plt

# --- 1. Load and Prepare the Data ---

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

# --- 2. Build the "Baseline" Model (Designed to Overfit) ---

# This model is intentionally large and complex to memorize the training data.
# Notice: No Dropout, No L1/L2, No Batch Normalization.

model = Sequential()

# Embedding Layer: Turns word indices (integers) into dense vectors of fixed size.
# We will use 32 dimensions for each word vector.
model.add(Embedding(input_dim=vocab_size, 
                    output_dim=32, 
                    input_length=maxlen))

# Flatten Layer: Converts the 2D output of Embedding (maxlen, 32) into a 1D vector.
model.add(Flatten())

# Hidden Layer 1: A very large Dense layer. This will help the model to overfit.
model.add(Dense(256, activation='relu'))

# Hidden Layer 2: Another large Dense layer to increase model capacity.
model.add(Dense(128, activation='relu'))

# Output Layer: A single neuron with a sigmoid function for binary classification (0 or 1).
model.add(Dense(1, activation='sigmoid'))

# Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy', # Loss function for binary classification
              metrics=['accuracy'])

# Print a summary of the model architecture
model.summary()


# --- 3. Train the Model ---

print("Starting model training...")
# We will use 20% of the training data as validation data to monitor overfitting.
# We train for 30 epochs, which is long enough to see overfitting happen.
history = model.fit(x_train, 
                    y_train,
                    epochs=30,
                    batch_size=128,
                    validation_split=0.2) # We need validation data to see overfitting
print("Model training complete.")

# --- 4. Plot the Results (The Proof of Overfitting) ---

# This plotting code is very important for your report.
# plt.show() will open a new window with the graphs.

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
plt.title('Training and validation loss')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()

# Plot 2: Training and Validation Accuracy
plt.subplot(1, 2, 2)
plt.plot(epochs, acc, 'bo', label='Training acc')
plt.plot(epochs, val_acc, 'b', label='Validation acc')
plt.title('Training and validation accuracy')
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()

# Show the plots in a new window
plt.show()

print("\n--- Model Evaluation on Test Data ---")
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f'Test Loss: {test_loss:.4f}')
print(f'Test Accuracy: {test_acc:.4f}')