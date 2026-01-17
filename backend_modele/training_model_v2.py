from tensorflow.keras import layers, models
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.applications.efficientnet import preprocess_input
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
from tensorflow.keras.optimizers import SGD
from tensorflow.keras.losses import CategoricalCrossentropy


# 1. Les repertoires des données du dataset:
TRAIN_DIR = "dataset_unifie/train"
VAL_DIR   = "dataset_unifie/val"
TEST_DIR  = "dataset_unifie/test"

# 2. Parametres d'entrainement:
IMG_SIZE   = (160, 160)
BATCH_SIZE = 16
EPOCHS     = 10



# 3. Augmentation des données:

train_aug = ImageDataGenerator(
    preprocessing_function=preprocess_input,
    rotation_range=15,
    zoom_range=0.15,
    brightness_range=[0.9, 1.1],
    horizontal_flip=True
)

val_test_aug = ImageDataGenerator(
    preprocessing_function=preprocess_input
)


# 4. Chargements des données depuis le dataset

train_data = train_aug.flow_from_directory(
    TRAIN_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=True
)

val_data = val_test_aug.flow_from_directory(
    VAL_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)

test_data = val_test_aug.flow_from_directory(
    TEST_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)


# 5. Le sauvegarde de l'ordre des classes extracté par flow_from_diretory():
class_names = list(train_data.class_indices.keys())
num_classes = len(class_names)

print("\nClasses utilisées :")
for i, name in enumerate(class_names):
    print(f"{i} → {name}")


# 6. l'utilisation du model pré-entrainé EfficientNet + fine-tuning partiel
base_model = EfficientNetB0(
    weights="imagenet",
    include_top=False,
    input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
    pooling="avg"
)

# Fine-tuning PARTIEL
base_model.trainable = True
for layer in base_model.layers[:-20]:
    layer.trainable = False


# 7. Construction du model pour la detection des maladies des plantes:
model = models.Sequential([
    base_model,
    layers.BatchNormalization(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.4),
    layers.Dense(num_classes, activation="softmax")
])


# 8. compilation du modele avec l'optimisateur SGD pour:
 # - augmenter la precision
 # - éviter le sur-apprentissage (overfitting)
model.compile(
    optimizer=SGD(learning_rate=0.005, momentum=0.9),
    loss=CategoricalCrossentropy(label_smoothing=0.1),
    metrics=["accuracy"]
)

# 9. callbacks:

callbacks = [
    EarlyStopping(
        monitor="val_accuracy",
        patience=3,
        restore_best_weights=True
    ),
    ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=2,
        min_lr=1e-6
    ),
    ModelCheckpoint(
        "model/v_final/meilleur_model_v2.keras",
        monitor="val_accuracy",
        save_best_only=True
    )
]


# 10. La phase d'entrainement:
print("\nDémarrage de l’entraînement")
model.fit(
    train_data,
    validation_data=val_data,
    epochs=EPOCHS,
    callbacks=callbacks,
    verbose=1
)


# 11. intergration des classes des maladies dans le modele:
model.class_names = class_names
model.save("modele_final.keras")



# 12. Evaluation final avec les données du test voir:
 # - la precision
 # - le taux de perte
test_loss, test_acc = model.evaluate(test_data, verbose=1)

print("\n resultat final:")
print(f"Accuracy test : {test_acc:.2%}")
print(f"Loss test     : {test_loss:.4f}")

