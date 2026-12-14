# Plant Disease Detection

A computer-vision project that classifies plant diseases from leaf images. The training pipeline uses transfer learning with an ImageNet-pretrained **EfficientNetB0** model, while a React and TypeScript frontend provides the application interface.

## Project at a glance

- **Model:** EfficientNetB0 with a project-specific classification head and partial fine-tuning.
- **Training workflow:** organize image datasets into training, validation, and test sets; apply image augmentation; train and save a Keras model.
- **Application structure:** a model/API backend and a Vite-powered React frontend.
- **Frontend stack:** React, TypeScript, Tailwind CSS, and Lucide icons.

## Repository structure

```text
.
├── backend_modele/
│   ├── apis/                 # Prediction API and API launcher
│   ├── class_names.json      # Class labels
│   ├── dataset_organization.py
│   ├── loading_dataset.py
│   ├── test_model.py
│   └── training_model_v2.py
└── frontend/
    ├── src/
    ├── public/
    ├── package.json
    └── vite.config.ts
```

## Model workflow

The training script reads images from `dataset_unifie/train`, `dataset_unifie/val`, and `dataset_unifie/test`. It resizes images to 160 × 160, applies training-time augmentation, and fine-tunes the final layers of EfficientNetB0. The classification head includes batch normalization, dropout, and a softmax output sized to the dataset classes.

Place the dataset and model artifacts where the scripts expect them before running the training or inference workflow. The repository does not include the image dataset itself.

## Frontend

From the frontend directory:

```bash
npm install
npm run dev
```

Available scripts include `npm run build`, `npm run lint`, and `npm run preview`.

## Backend

The prediction API and its launcher are in `backend_modele/apis/`. Review the API files and configure the model and Python dependencies for your environment before starting the service. Model files and datasets may need to be prepared separately.

## Notes

- Predictions depend on the class labels and image distribution used during training.
- The repository does not publish benchmark metrics; evaluate the trained model on a held-out dataset before relying on predictions.
- Keep datasets, credentials, and large generated model artifacts out of source control unless they are intentionally distributed.

## License

No license is currently specified in this repository.
