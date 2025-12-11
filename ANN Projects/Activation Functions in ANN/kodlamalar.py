import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import numpy as np

# --- 1. Veri Setini Yükle ve Hazırla (Iris Dataset) ---
# 
iris = load_iris()
X = iris.data
y = iris.target

# Veriyi train ve validation olarak ayır
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Veriyi ölçeklendir (StandardScaler)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_val = scaler.transform(X_val)

# Veriyi PyTorch Tensor'larına dönüştür
X_train_tensor = torch.tensor(X_train, dtype=torch.float32)
y_train_tensor = torch.tensor(y_train, dtype=torch.long)
X_val_tensor = torch.tensor(X_val, dtype=torch.float32)
y_val_tensor = torch.tensor(y_val, dtype=torch.long)

# DataLoader oluştur
train_dataset = TensorDataset(X_train_tensor, y_train_tensor)
val_dataset = TensorDataset(X_val_tensor, y_val_tensor)
train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=16)

# --- 2. MLP Modelini Tanımla ---
#  İki gizli katmanlı MLP
class MLP(nn.Module):
    def __init__(self, input_size, hidden_size1, hidden_size2, output_size, activation_fn):
        super(MLP, self).__init__()
        self.layer1 = nn.Linear(input_size, hidden_size1)
        self.activation_fn1 = activation_fn
        self.layer2 = nn.Linear(hidden_size1, hidden_size2)
        self.activation_fn2 = activation_fn
        self.output_layer = nn.Linear(hidden_size2, output_size)

    def forward(self, x):
        x = self.layer1(x)
        x = self.activation_fn1(x)
        x = self.layer2(x)
        x = self.activation_fn2(x)
        x = self.output_layer(x)
        return x

# --- 3. Deney Parametrelerini Belirle ---
#  Tüm deneyler için sabit parametreler
INPUT_SIZE = X_train.shape[1]  # 4 (Iris özellikleri)
HIDDEN_SIZE_1 = 32
HIDDEN_SIZE_2 = 16
OUTPUT_SIZE = len(np.unique(y))  # 3 (Iris sınıfları)
LEARNING_RATE = 0.001
EPOCHS = 100
OPTIMIZER_TYPE = optim.Adam # Tüm deneylerde aynı optimizer kullanılacak

# Test edilecek aktivasyon fonksiyonları
# 
activation_functions = {
    "Sigmoid": nn.Sigmoid(),
    "Tanh": nn.Tanh(),
    "ReLU": nn.ReLU(),
    "LeakyReLU": nn.LeakyReLU(),
    "ELU": nn.ELU()
}

# Sonuçları saklamak için bir dictionary
results = {}

# Kayıp fonksiyonu (Loss Function)
criterion = nn.CrossEntropyLoss()

# --- 4. Deney Döngüsü ---
for name, act_fn in activation_functions.items():
    print(f"--- Eğitim Başlıyor: {name} ---")
    
    # Modeli başlat
    model = MLP(INPUT_SIZE, HIDDEN_SIZE_1, HIDDEN_SIZE_2, OUTPUT_SIZE, act_fn)
    
    # Optimizer'ı başlat
    #  Her deney için aynı optimizer ve öğrenme oranı
    optimizer = OPTIMIZER_TYPE(model.parameters(), lr=LEARNING_RATE)
    
    # Her epoch için kayıp ve doğruluğu sakla
    # 
    epoch_train_loss = []
    epoch_train_acc = []
    epoch_val_loss = []
    epoch_val_acc = []
    
    for epoch in range(EPOCHS):
        # --- Eğitim (Training) ---
        model.train()
        train_loss = 0.0
        correct_train = 0
        total_train = 0
        
        for inputs, labels in train_loader:
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            train_loss += loss.item() * inputs.size(0)
            _, predicted = torch.max(outputs.data, 1)
            total_train += labels.size(0)
            correct_train += (predicted == labels).sum().item()

        avg_train_loss = train_loss / len(train_loader.dataset)
        avg_train_acc = 100 * correct_train / total_train
        epoch_train_loss.append(avg_train_loss)
        epoch_train_acc.append(avg_train_acc)

        # --- Doğrulama (Validation) ---
        model.eval()
        val_loss = 0.0
        correct_val = 0
        total_val = 0
        
        with torch.no_grad():
            for inputs, labels in val_loader:
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                
                val_loss += loss.item() * inputs.size(0)
                _, predicted = torch.max(outputs.data, 1)
                total_val += labels.size(0)
                correct_val += (predicted == labels).sum().item()

        avg_val_loss = val_loss / len(val_loader.dataset)
        avg_val_acc = 100 * correct_val / total_val
        epoch_val_loss.append(avg_val_loss)
        epoch_val_acc.append(avg_val_acc)
        
        if (epoch + 1) % 20 == 0:
            print(f'Epoch [{epoch+1}/{EPOCHS}], Train Loss: {avg_train_loss:.4f}, Train Acc: {avg_train_acc:.2f}%, Val Loss: {avg_val_loss:.4f}, Val Acc: {avg_val_acc:.2f}%')

    # Bu aktivasyon fonksiyonunun sonuçlarını kaydet
    results[name] = {
        'train_loss': epoch_train_loss,
        'train_acc': epoch_train_acc,
        'val_loss': epoch_val_loss,
        'val_acc': epoch_val_acc
    }

print("--- Tüm Eğitimler Tamamlandı ---")

# --- 5. Sonuçları Grafikleştirme (Plots) ---
# [cite: 34, 46] Bu grafikleri raporuna ekleyebilirsin.

# Kayıp (Loss) Grafiği
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
for name, data in results.items():
    plt.plot(data['val_loss'], label=f'{name} (Val)')
plt.title('Validation Loss Curves')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()
plt.grid(True)

# Doğruluk (Accuracy) Grafiği
plt.subplot(1, 2, 2)
for name, data in results.items():
    plt.plot(data['val_acc'], label=f'{name} (Val)')
plt.title('Validation Accuracy Curves')
plt.xlabel('Epochs')
plt.ylabel('Accuracy (%)')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# Eğitim eğrilerini de görmek istersen:
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
for name, data in results.items():
    plt.plot(data['train_loss'], label=f'{name} (Train)')
plt.title('Training Loss Curves')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
for name, data in results.items():
    plt.plot(data['train_acc'], label=f'{name} (Train)')
plt.title('Training Accuracy Curves')
plt.xlabel('Epochs')
plt.ylabel('Accuracy (%)')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()