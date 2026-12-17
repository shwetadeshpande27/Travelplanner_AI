from agents.destination_agent import destination_agent
from agents.budget_agent import budget_agent
from agents.weather_agent import weather_agent


print("=" * 60)
print("TESTING DESTINATION AGENT")
print("=" * 60)

destination_result = destination_agent(
    destination="Goa",
    days=4,
    interests="Beaches, Food, Adventure"
)

print(destination_result)


print("\n" + "=" * 60)
print("TESTING BUDGET AGENT")
print("=" * 60)

budget_result = budget_agent(
    destination="Goa",
    days=4,
    people=3,
    budget=30000
)

print(budget_result)


print("\n" + "=" * 60)
print("TESTING WEATHER AGENT")
print("=" * 60)

weather_result = weather_agent(
    destination="Goa"
)

print(weather_result)


print("\n" + "=" * 60)
print("ALL AGENTS TEST COMPLETED")
print("=" * 60)