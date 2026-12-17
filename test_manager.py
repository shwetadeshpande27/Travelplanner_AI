from agents.manager_agent import travel_manager


result = travel_manager(
    destination="Goa",
    days=4,
    people=3,
    budget=30000,
    interests="Beaches, Food, Adventure"
)


print("\n")
print("=" * 60)
print("FINAL TRAVEL ITINERARY")
print("=" * 60)

print(result)

print("\n" + "=" * 60)
print("MULTI-AGENT TRAVEL PLANNER COMPLETED")
print("=" * 60)