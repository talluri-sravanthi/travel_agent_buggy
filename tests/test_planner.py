from agent.planner import DayPlan, Itinerary, total_cost


def test_total_cost():
    plan = Itinerary(destination="Goa", days=[DayPlan(day=1, activities=["beach"], cost=1500.0),
                                             DayPlan(day=2, activities=["fort"], cost=2500.0)])
    assert total_cost(plan) == 4000.0
