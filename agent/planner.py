from langchain_openai import ChatOpenAI
from pydantic import BaseModel

from .config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL


class DayPlan(BaseModel):
    day: int
    activities: list[str]
    cost: float


class Itinerary(BaseModel):
    destination: str
    days: list[DayPlan]


def make_llm() -> ChatOpenAI:
    return ChatOpenAI(model=LLM_MODEL, base_url=LLM_BASE_URL, api_key=LLM_API_KEY, temperature=0)


def plan_trip(destination: str, days: int, budget: float) -> Itinerary:
    llm = make_llm().with_structured_output(Itinerary)
    prompt = (f"Plan a {days}-day trip to {destination} within a budget of {budget} INR. "
              "Give activities and an estimated cost for each day.")
    return llm.invoke(prompt)


def total_cost(plan: Itinerary) -> float:
    return sum(d.cost for d in plan.days)


def summary(plan: Itinerary) -> str:
    total = total_cost(plan)
    return "Total estimated cost: " + total + " INR"
