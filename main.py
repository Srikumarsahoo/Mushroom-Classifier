from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from frontend.app import router as frontend_router
from schema.user_input import MushroomInput
from schema.predict_response import PredictionResponse

from model.predict import predict_mushroom

app = FastAPI(
    title="Mushroom Classifier"
)


app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(frontend_router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(user: MushroomInput):

    pred, conf = predict_mushroom(
        user.model_dump()
    )

    result = (
        "Poisonous"
        if pred == "p"
        else "Edible"
    )

    return PredictionResponse(
        prediction=result,
        confidence=round(conf*100,2)
    )
