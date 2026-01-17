import os


def preparer_dataset_unifie(dossier_base='dataset_plantes'):

    import shutil

    # Dossiers de sortie
    dossiers_sortie = {
        'train': 'dataset_unifie/train',
        'val': 'dataset_unifie/val',
        'test': 'dataset_unifie/test'
    }

    # Créer les dossiers de sortie
    for dossier in dossiers_sortie.values():
        os.makedirs(dossier, exist_ok=True)

    print("Regroupement des images...")

    # Parcourir chaque espèce
    for espece in os.listdir(dossier_base):
        espece_path = os.path.join(dossier_base, espece)

        if os.path.isdir(espece_path):
            # Pour chaque split (Train, Val, Test)
            for split in ['Train', 'Val', 'Test']:
                split_path = os.path.join(espece_path, split)

                if os.path.exists(split_path):
                    # Pour chaque maladie dans ce split
                    for maladie in os.listdir(split_path):
                        maladie_path = os.path.join(split_path, maladie)

                        if os.path.isdir(maladie_path):
                            # Nom de classe: Espèce_Maladie
                            # IMPORTANT: Remplace les espaces par des underscores
                            nom_classe = f"{espece}_{maladie}".replace(" ", "_")

                            # Déterminer le dossier de destination
                            if split.lower() == 'train':
                                dest_dir = os.path.join(dossiers_sortie['train'], nom_classe)
                            elif split.lower() == 'val':
                                dest_dir = os.path.join(dossiers_sortie['val'], nom_classe)
                            else:  # Test
                                dest_dir = os.path.join(dossiers_sortie['test'], nom_classe)

                            os.makedirs(dest_dir, exist_ok=True)

                            # Copier les images
                            images = [f for f in os.listdir(maladie_path)
                                      if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

                            for img in images:
                                src = os.path.join(maladie_path, img)
                                dst = os.path.join(dest_dir, f"{espece}_{maladie}_{img}")
                                shutil.copy2(src, dst)

    return dossiers_sortie

preparer_dataset_unifie()