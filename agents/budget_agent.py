from tools.budget_tool import calculate_budget


# --------------------------------------------------
# BUDGET AGENT
# --------------------------------------------------

def budget_agent(
    destination,
    days,
    people,
    budget
):
    """
    Budget Agent

    Uses the Python Budget Tool to perform
    the actual budget calculation.

    No LLM call is required here because
    arithmetic should be handled by Python.
    """

    calculated_budget = calculate_budget(
        days=days,
        people=people,
        total_budget=budget
    )

    return {
        "destination": destination,
        "days": days,
        "people": people,
        "budget": budget,
        "hotel_cost": calculated_budget["hotel_cost"],
        "food_cost": calculated_budget["food_cost"],
        "transport_cost": calculated_budget["transport_cost"],
        "activity_cost": calculated_budget["activity_cost"],
        "total_estimated_cost": calculated_budget["total_estimated_cost"],
        "cost_per_person": calculated_budget["cost_per_person"],
        "remaining_budget": calculated_budget["remaining_budget"]
    }