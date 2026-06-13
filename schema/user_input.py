from typing import Literal

from pydantic import BaseModel, Field


class MushroomInput(BaseModel):
    odor: Literal["a", "l", "c", "y", "f", "m", "n", "p", "s"] = Field(
        ..., examples=["n"]
    )
    bruises: Literal["t", "f"] = Field(..., examples=["t"])
    gill_color: Literal["k", "n", "b", "h", "g", "r", "o", "p", "u", "e", "w", "y"] = (
        Field(..., examples=["w"])
    )
    spore_print_color: Literal["k", "n", "b", "h", "r", "o", "u", "w", "y"] = Field(
        ..., examples=["n"]
    )
    cap_color: Literal["n", "b", "c", "g", "r", "p", "u", "e", "w", "y"] = Field(
        ..., examples=["n"]
    )
    habitat: Literal["g", "l", "m", "p", "u", "w", "d"] = Field(..., examples=["g"])
