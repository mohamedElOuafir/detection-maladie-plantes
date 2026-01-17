import uvicorn

if __name__ == "__main__":
    uvicorn.run("prediction_maladie_api:app", host="localhost", port=8000)