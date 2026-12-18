from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from .planner import plan_trip, summary
from .tools import hotel_price, weather


class TripState(TypedDict, total=False):
    destination: str
    days: int
    budget: float
    weather: str
    hotel_cost: float
    plan: dict
    summary: str


def check_weather(state: TripState) -> TripState:
    return {"weather": weather.invoke({"city": state["destination"]})}


def price_hotels(state: TripState) -> TripState:
    return {"hotel_cost": hotel_price.invoke({"city": state["destination"], "nights": state["days"] - 1})}


def make_plan(state: TripState) -> TripState:
    remaining = state["budget"] - state["hotel_cost"]
    plan = plan_trip(state["destination"], state["days"])
    return {"plan": plan.model_dump(), "summary": summary(plan)}


def within_budget(state: TripState) -> TripState:
    if state["plan"]["total"] > state["budget"]:
        return {"summary": f"Over budget! {itinerary}"}
    return {}


def build():
    g = StateGraph(TripState)
    g.add_node("check_weather", check_weather)
    g.add_node("price_hotels", price_hotels)
    g.add_node("make_plan", make_plan)
    g.add_node("within_budget", within_budget)
    g.add_edge(START, "check_weather")
    g.add_edge("check_weather", "price_hotels")
    g.add_edge("price_hotels", "make_plan")
    g.add_edge("make_plan", "within_budget")
    g.add_edge("within_budget", END)
    return g.compile()


def run(destination: str, days: int, budget: float) -> dict:
    app = build()
    return app.run({"destination": destination, "days": days, "budget": budget})
