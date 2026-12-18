from fastapi import FastAPI
from pydantic import BaseModel, Field

from .graph import run
from .utils import format_inr

app = FastAPI(title="Travel Planning Agent")


class TripIn(BaseModel):
    destination: str = Field(min_length=2, max_length=40)
    days: int = Field(ge=1, le=14)
    budget: float = Field(gt=0)


@app.post("/plan")
def plan(body: TripIn) -> dict:
    result = run(body.destination, body.days, body.budget)
    return {"summary": result["summary"], "budget": format_inr(body.budget)}
