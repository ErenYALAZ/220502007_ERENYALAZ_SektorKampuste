import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
import os

# Veri Yolları
DATA_DIR = 'data/raw-img'
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 2

print("Veri seti taranıyor...")

# Veri Artırma ve Yükleme
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest',
    validation_split=0.2  # %20 Doğrulama
)

print("Eğitim verisi hazırlanıyor...")
train_generator = train_datagen.flow_from_directory(
    DATA_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training'
)

print("Doğrulama verisi hazırlanıyor...")
validation_generator = train_datagen.flow_from_directory(
    DATA_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation'
)

# Sınıf İsimlerini Kaydetme
class_names = list(train_generator.class_indices.keys())
print(f"Sınıflar: {class_names}")
with open('class_names.txt', 'w') as f:
    for name in class_names:
        f.write(name + '\n')

# Temel Model (Transfer Learning)
base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))

# --- İNCE AYAR (FINE-TUNING) STRATEJİSİ ---
# Modeli tamamen dondurmak yerine, son 50 katmanını çözüyoruz.
# Bu sayede model "hayvan" şekillerine daha hassas hale gelecek.
base_model.trainable = True
for layer in base_model.layers[:-50]:
    layer.trainable = False

# Yeni Baş (Head) Ekleme
x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(256, activation='relu')(x) # Kapasiteyi biraz artırdık
x = Dropout(0.4)(x)
predictions = Dense(len(class_names), activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=predictions)

# Modeli Derleme (Öğrenme oranını biraz düşürdük çünkü model artık daha hassas)
model.compile(optimizer=Adam(learning_rate=0.00005),
              loss='categorical_crossentropy',
              metrics=['accuracy', tf.keras.metrics.Precision(name='precision'), tf.keras.metrics.Recall(name='recall')])

print("Model özeti:")
# model.summary()

# Modeli Eğitme
print("Eğitim başlıyor...")
history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // BATCH_SIZE,
    validation_data=validation_generator,
    validation_steps=validation_generator.samples // BATCH_SIZE,
    epochs=EPOCHS
)

# Modeli Kaydetme
print("Model kaydediliyor...")
model.save('animal_model.h5')
print("Model başarıyla kaydedildi: animal_model.h5")
