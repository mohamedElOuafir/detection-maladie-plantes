import numpy as np
import tensorflow as tf
from PIL import Image
from tensorflow.keras.applications.efficientnet import preprocess_input
import os
import io
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

maladie_descriptions = {
    # --- Pommier (Apple) ---
    "Apple_Scab": "Maladie fongique causée par Venturia inaequalis. Symptômes: taches vert olive à noires, déformées et croûtées sur feuilles et fruits. Affaiblit l'arbre et réduit la qualité des fruits.",
    "Apple_Black_Rot": "Maladie fongique (Botryosphaeria obtusa). 'Pourriture noire' sur fruits (pourriture brune concentrique). Sur feuilles, taches pourpres puis trous. Sur rameaux, chancres.",
    "Apple_Cedar_Apple_Rust": "Maladie fongique complexe (Gymnosporangium juniperi-virginianae) nécessitant 2 hôtes. Taches jaune-orange vif sur feuilles. Affaiblissement et chute prématurée des feuilles.",
    "Apple_Healthy": "Feuilles de pommier sans taches, décoloration, déformation ou signes visibles de maladie. Couleur et texture uniformes.",

    # --- Poivron (Bell Pepper) ---
    "Bell_Pepper_Bacterial_Spot": "Maladie bactérienne (Xanthomonas spp.). Petites taches imbibées d'eau sur feuilles devenant nécrotiques avec centre beige et bordure jaune. Peut tacher les fruits.",
    "Bell_Pepper_Healthy": "Feuilles de poivron vertes, fermes, sans lésions ni taches. Port normal de la plante.",

    # --- Cerisier (Cherry) ---
    "Cherry_Healthy": "Feuilles de cerisier d'un vert uniforme, sans poudre blanche, taches ou trous. Aspect vigoureux.",
    "Cherry_Powdery_Mildew": "Maladie fongique. Revêtement blanc poudreux caractéristique sur feuilles et jeunes pousses. Peut déformer les feuilles et réduire la vigueur.",

    # --- Maïs (Corn / Maize) ---
    "Corn_(Maize)_Cercospora_Leaf_Spot": "Maladie fongique (Cercospora zeae-maydis). Taches longues et rectangulaires, grisâtres à brunes avec bordures brun-rouge, limitées par les nervures.",
    "Corn_(Maize)_Common_Rust": "Maladie fongique (Puccinia sorghi). Petites pustules poudreuses de couleur rouille (brun-orange) sur les deux faces des feuilles. Peut réduire le rendement.",
    "Corn_(Maize)_Healthy": "Feuilles de maïs vertes, larges et sans taches, stries ou pustules colorées. Croissance normale.",
    "Corn_(Maize)_Northern_Leaf_Blight": "Fongique (Exserohilum turcicum). Grandes lésions elliptiques ou en forme de cigare, gris-vert à brun chamois. Peut causer une défoliation sévère.",

    # --- Vigne (Grape) ---
    "Grape_Black_Rot": "Maladie fongique (Guignardia bidwellii). Taches brunes sur feuilles avec petits points noirs (fructifications). Pourriture noire et momification des baies.",
    "Grape_Esca_(Black_Measles)": "Maladie complexe du bois (champignons). Symptômes foliaires : 'tigrures' (stries chlorotiques) et nécroses entre nervures. Baies tachetées ('Black Measles').",
    "Grape_Healthy": "Feuilles de vigne intactes, sans taches, décolorations ou trous. Lobes bien formés et couleur uniforme.",
    "Grape_Leaf_Blight": "(Probablement Isariopsis Leaf Spot). Taches angulaires, brun foncé à noires sur feuilles, délimitées par les nervures. Peut mener à une défoliation.",

    # --- Pêcher (Peach) ---
    "Peach_Bacterial_Spot": "Maladie bactérienne (Xanthomonas arboricola pv. pruni). Taches angulaires, brun violacé sur feuilles, souvent se détachant créant un effet 'shothole'. Lésions sur fruits et rameaux.",
    "Peach_Healthy": "Feuilles de pêcher lancéolées, vert clair, sans taches ni déformations. Aspect sain.",

    # --- Pomme de terre (Potato) ---
    "Potato_Early_Blight": "Maladie fongique (Alternaria solani). Taches brunes circulaires avec anneaux concentriques visibles ('cible'), souvent d'abord sur vieilles feuilles.",
    "Potato_Healthy": "Feuilles de pomme de terre composées, vertes, sans taches ciblées ou moisissures. Port dressé normal.",
    "Potato_Late_Blight": "Maladie dévastatrice (Phytophthora infestans). Taches huileuses, brun verdâtre s'étendant rapidement, avec moisissure blanche par temps humide. Peut détruire la culture.",

    # --- Fraisier (Strawberry) ---
    "Strawberry_Healthy": "Feuilles de fraisier trifoliées, vert foncé, sans brûlure des bords, taches pourpres ou dépérissement.",
    "Strawberry_Leaf_Scorch": "Maladie fongique (Diplocarpon earlianum). Petites taches pourpre foncé sur feuilles s'élargissant. Feuilles semblent 'brûlées' et peuvent mourir.",

    # --- Tomate (Tomato) ---
    "Tomato_Bacterial_Spot": "Maladie bactérienne (Xanthomonas spp.). Petites taches noires ou brun foncé, souvent avec halo jaune, sur feuilles et fruits. Lésions légèrement surélevées.",
    "Tomato_Early_Blight": "Fongique (Alternaria linariae = A. tomatophila). Taches noires ou brunes avec anneaux concentriques sur feuilles, tiges et fruits. Commence sur feuilles âgées.",
    "Tomato_Healthy": "Feuilles de tomate vertes et uniformes, sans taches, frisolis ou jaunissement. Plante robuste.",
    "Tomato_Late_Blight": "Maladie grave (Phytophthora infestans). Lésions brun-vert irrégulières sur feuilles, avec moisissure blanche en conditions humides. Pourriture rapide des fruits.",
    "Tomato_Septoria_Leaf_Spot": "Fongique (Septoria lycopersici). Nombreuses petites taches circulaires beiges avec bordure brune et centre ponctué de noir (pycnides). Défolie la plante par le bas.",
    "Tomato_Yellow_Leaf_Curl_Virus": "Maladie virale transmise par l'aleurode (Bemisia tabaci). Feuilles jaunissantes, recourbées vers le haut et bords enroulés. Fort rabougrissement de la plante."
}




model = None
class_names = []



def initialize_model():
    global model, class_names
    if model is None:  # Seulement la première fois
        model = tf.keras.models.load_model(os.path.join(BASE_DIR, "model/v_final/modele_final.keras"))
    if len(class_names) == 0:
        with open(os.path.join(BASE_DIR, 'class_names.json'), 'r') as f:
            class_names = json.load(f)
initialize_model()




def getMaladieClasse(image_plante: bytes):
    # Convertir bytes → image PIL
    img = Image.open(io.BytesIO(image_plante)).convert("RGB")

    img = img.resize((160, 160))

    # PIL → numpy
    img_arr = np.array(img)

    # Prétraitement EfficientNet
    img_arr = preprocess_input(img_arr)

    # Ajouter dimension batch
    img_arr = np.expand_dims(img_arr, axis=0)

    # Prédiction
    predictions = model.predict(img_arr, verbose=0)[0]

    idx = int(np.argmax(predictions))
    precision = round(float(predictions[idx]) * 100, 2)

    predicted_class = class_names[idx]

    description = maladie_descriptions[predicted_class]

    # Détection sain / malade
    is_healthy = "healthy" in predicted_class.lower()


    return is_healthy, predicted_class, precision, description


