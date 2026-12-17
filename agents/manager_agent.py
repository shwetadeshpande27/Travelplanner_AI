from agents.destination_agent import destination_agent
from agents.budget_agent import budget_agent
from agents.weather_agent import weather_agent
from agents.final_planner_agent import final_planner_agent


# =========================================================
# TRAVEL MANAGER AGENT
# =========================================================

def travel_manager(
    destination,
    days,
    people,
    budget,
    interests
):

    print("\n" + "=" * 60)
    print("TRAVEL MANAGER AGENT STARTED")
    print("=" * 60)

    # =====================================================
    # 1. DESTINATION AGENT
    # =====================================================

    print("\n[1/4] Running Destination Agent...")

    destination_result = destination_agent(
        destination=destination,
        days=days,
        interests=interests
    )

    print("Destination Agent completed.")


    # =====================================================
    # 2. BUDGET AGENT
    # =====================================================

    print("\n[2/4] Running Budget Agent...")

    budget_result = budget_agent(
        destination=destination,
        days=days,
        people=people,
        budget=budget
    )

    print("Budget Agent completed.")


    # =====================================================
    # 3. WEATHER AGENT
    # =====================================================

    print("\n[3/4] Running Weather Agent...")

    weather_result = weather_agent(
        destination=destination
    )

    print("Weather Agent completed.")


    # =====================================================
    # 4. FINAL PLANNER AGENT
    # =====================================================

    print("\n[4/4] Running Final Planner Agent...")

    final_result = final_planner_agent(
        destination=destination,
        days=days,
        people=people,
        budget=budget,
        interests=interests,
        destination_result=destination_result,
        budget_result=budget_result,
        weather_result=weather_result
    )

    print("Final Planner Agent completed.")


    # =====================================================
    # FINAL RESULT
    # =====================================================

    print("\n" + "=" * 60)
    print("FINAL TRAVEL PLAN CREATED")
    print("=" * 60)

    return final_result