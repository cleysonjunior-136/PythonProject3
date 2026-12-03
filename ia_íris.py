# IA em Python - Classificador de Flores Íris com Rede Neural
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical

# 1. Carregar os dados
iris = load_iris()
X = iris.data          # características (4)
y = iris.target        # classes (0,1,2)

# 2. Pré-processamento
# One-hot encoding para as classes (ex: 0 -> [1,0,0])
y_cat = to_categorical(y, num_classes=3)

# Divisão treino/teste (80% / 20%)
X_train, X_test, y_train, y_test = train_test_split(X, y_cat, test_size=0.2, random_state=42)

# Padronização (média 0, desvio 1) para melhor desempenho
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 3. Construção da rede neural
model = Sequential([
    Dense(10, activation='relu', input_shape=(4,)),   # camada oculta com 10 neurônios
    Dense(8, activation='relu'),                      # segunda camada oculta
    Dense(3, activation='softmax')                   # camada de saída (3 classes)
])

# 4. Compilação
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# 5. Treinamento
print("Treinando a IA...")
history = model.fit(X_train, y_train,
                    epochs=100,
                    batch_size=8,
                    validation_split=0.1,
                    verbose=1)

# 6. Avaliação
test_loss, test_acc = model.evaluate(X_test, y_test, verbose=0)
print(f"\n✅ Acurácia no teste: {test_acc:.2f}")

# 7. Previsão de um novo exemplo
# Vamos usar a primeira amostra do teste (já padronizada)
amostra = X_test[0].reshape(1, -1)
predicao = model.predict(amostra)
classe_prevista = np.argmax(predicao)
classe_real = np.argmax(y_test[0])
print(f"🔮 Previsão para amostra: classe {classe_prevista} (real: {classe_real})")
print(f"   Probabilidades: {predicao[0]}")

# (Opcional) Gráfico da evolução da perda/acuracidade
import matplotlib.pyplot as plt

plt.figure(figsize=(12,4))
plt.subplot(1,2,1)
plt.plot(history.history['loss'], label='Treino')
plt.plot(history.history['val_loss'], label='Validação')
plt.title('Perda')
plt.legend()

plt.subplot(1,2,2)
plt.plot(history.history['accuracy'], label='Treino')
plt.plot(history.history['val_accuracy'], label='Validação')
plt.title('Acurácia')
plt.legend()
plt.show()