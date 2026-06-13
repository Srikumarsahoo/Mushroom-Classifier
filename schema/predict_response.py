from pydantic import BaseModel, Field


class PredictionResponse(BaseModel):
    prediction: str = Field(..., examples=["Edible"])
    confidence: float = Field(..., ge=0, le=100, examples=[98.75])
