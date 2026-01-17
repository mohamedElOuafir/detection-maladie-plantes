from fastapi import FastAPI, File, UploadFile
from starlette.middleware.cors import CORSMiddleware
from test_model import getMaladieClasse


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Api pour predire la maladie du plante
@app.post("/maladie/prediction")
async def prediction(planteImage: UploadFile = File(...)):


    # Lire l'image directement depuis l'upload (sans fichier temporaire)
    image = await planteImage.read()

    # Recuperration du resultats depuis le model:
    is_healthy, maladie, precision, description = getMaladieClasse(image)


    if is_healthy:
        return {
            "malade": False,
            "precision": precision,
            "planteName": maladie.split('_')[0],
        }
    else:
        return {
            "malade": True,
            "precision": precision,
            "maladieName": maladie,
            "description": description
        }




