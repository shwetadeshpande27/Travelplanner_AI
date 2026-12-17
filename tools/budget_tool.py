def calculate_budget(days, people, total_budget):
    """
    Calculate an approximate travel budget.
    """

    # Approximate per-person daily costs
    hotel_per_person = 1000
    food_per_person = 500
    transport_per_person = 300
    activities_per_person = 300

    hotel_cost = days * people * hotel_per_person
    food_cost = days * people * food_per_person
    transport_cost = days * people * transport_per_person
    activity_cost = days * people * activities_per_person

    total_estimated_cost = (
        hotel_cost
        + food_cost
        + transport_cost
        + activity_cost
    )

    cost_per_person = total_estimated_cost / people

    remaining_budget = total_budget - total_estimated_cost

    return {
        "days": days,
        "people": people,
        "total_budget": total_budget,
        "hotel_cost": hotel_cost,
        "food_cost": food_cost,
        "transport_cost": transport_cost,
        "activity_cost": activity_cost,
        "total_estimated_cost": total_estimated_cost,
        "cost_per_person": cost_per_person,
        "remaining_budget": remaining_budget
    }