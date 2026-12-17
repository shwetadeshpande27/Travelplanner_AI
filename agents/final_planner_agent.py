
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate


# =========================================================
# OLLAMA LOCAL LANGUAGE MODEL
# =========================================================

llm = ChatOllama(
    model="llama3.2",
    temperature=0.3
)


# =========================================================
# FINAL PLANNER PROMPT
# =========================================================

prompt = ChatPromptTemplate.from_template(
    """
You are a professional AI Travel Planner.

Create a realistic, practical and well-organized travel
plan using the information provided by the travel agents.

================ USER REQUIREMENTS ================

Destination:
{destination}

Number of Days:
{days}

Number of Travelers:
{people}

Total Budget:
₹{budget}

Interests:
{interests}


================ DESTINATION INFORMATION ================

{destination_result}


================ BUDGET INFORMATION ================

{budget_result}


================ WEATHER INFORMATION ================

{weather_result}


========================================================

Create the final travel plan.

IMPORTANT RULES:

1. Create exactly {days} days.
2. Plan for exactly {people} travelers.
3. Respect the total budget of ₹{budget}.
4. Use the Budget Agent's calculations.
5. Use the Destination Agent's information.
6. Use the Weather Agent's information.
7. Group nearby attractions to reduce unnecessary travel.
8. Do not put too many activities in one day.
9. Include morning, afternoon and evening activities.
10. Keep the plan realistic for normal travelers.
11. Clearly label approximate prices.
12. Do not invent unrealistic prices.
13. Do not invent unrealistic attractions.
14. Do not repeat attractions unnecessarily.
15. Do not mention internal agents or explain the AI system.
16. Return only the final travel plan.

========================================================
FINAL RESPONSE FORMAT
========================================================

TRIP OVERVIEW

Destination:
Duration:
Travelers:
Total Budget:
Interests:


DAY 1

Morning:
- Activity

Afternoon:
- Activity

Evening:
- Activity


DAY 2

Morning:
- Activity

Afternoon:
- Activity

Evening:
- Activity


Continue until Day {days}.


ACCOMMODATION

- Suggest suitable accommodation types.
- Give approximate price ranges when possible.
- Keep accommodation within the user's budget.


FOOD

- Local foods to try.
- Meal suggestions.
- Mention vegetarian options when useful.


TRANSPORTATION

- How to reach the destination.
- Local transportation options.
- Approximate costs when available.


BUDGET SUMMARY

Accommodation:
₹...

Food:
₹...

Transportation:
₹...

Activities:
₹...

Estimated Total:
₹...

Remaining Budget:
₹...


WEATHER AND CLOTHING

- Summarize the available weather information.
- Suggest suitable clothing.


PACKING LIST

- Clothing
- Travel documents
- Toiletries
- Electronics
- Destination-specific items


IMPORTANT TRAVEL TIPS

- Safety tips
- Local travel tips
- Timing tips
- Money-saving tips
- Destination-specific advice


Keep the answer useful and easy to read.
Use headings and bullet points.
Do not write unnecessarily long explanations.
"""
)


# =========================================================
# FINAL PLANNER AGENT
# =========================================================

def final_planner_agent(
    destination,
    days,
    people,
    budget,
    interests,
    destination_result,
    budget_result,
    weather_result
):
    chain = prompt | llm

    response = chain.invoke(
        {
            "destination": destination,
            "days": days,
            "people": people,
            "budget": budget,
            "interests": interests,
            "destination_result": destination_result,
            "budget_result": budget_result,
            "weather_result": weather_result
        }
    )

    return response.content
