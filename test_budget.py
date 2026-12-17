from tools.budget_tool import calculate_budget


result = calculate_budget(
    days=4,
    people=3,
    total_budget=30000
)

print("=" * 60)
print("BUDGET TOOL RESULT")
print("=" * 60)

for key, value in result.items():
    print(f"{key}: {value}")