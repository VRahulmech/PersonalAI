from pydantic import BaseModel, Field
from typing import Literal

class MoodAnalyzerOutput(BaseModel):
    mood: Literal["angry", "sad", "happy",
    "romantic", "fun", "horny",
    "joyful", "flirty", "confused", "uncertain"] = Field(description="Mood output")

    seriousness: Literal["very serious", "serious", "neutral", "funny"] = Field(description="Seriousness output")
