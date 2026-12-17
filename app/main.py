from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from agents.manager_agent import travel_manager

from app.database import (
    create_table,
    save_trip,
    get_all_trips,
    get_trip
)


# =========================================================
# FASTAPI APPLICATION
# =========================================================

app = FastAPI(
    title="Smart Travel Planner",
    description="Multi-Agent AI Travel Planner",
    version="1.0"
)


# =========================================================
# TEMPLATES
# =========================================================

templates = Jinja2Templates(
    directory="templates"
)


# =========================================================
# STATIC FILES
# =========================================================

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# =========================================================
# DATABASE
# =========================================================

create_table()


# =========================================================
# HOME PAGE
# =========================================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "request": request
        }
    )


# =========================================================
# TRAVEL PLANNER PAGE
# =========================================================

@app.get("/planner", response_class=HTMLResponse)
async def planner_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "answer": None
        }
    )


# =========================================================
# GENERATE TRAVEL PLAN
# =========================================================

@app.post("/planner", response_class=HTMLResponse)
async def generate_trip(
    request: Request,

    destination: str = Form(...),

    days: int = Form(...),

    people: int = Form(...),

    budget: float = Form(...),

    interests: str = Form(...)
):

    try:

        print("\n")
        print("=" * 60)
        print("GENERATING TRAVEL PLAN")
        print("=" * 60)

        print(f"Destination : {destination}")
        print(f"Days        : {days}")
        print(f"People      : {people}")
        print(f"Budget      : ₹{budget}")
        print(f"Interests   : {interests}")

        # -------------------------------------------------
        # RUN MULTI-AGENT SYSTEM
        # -------------------------------------------------

        result = travel_manager(
            destination=destination,
            days=days,
            people=people,
            budget=budget,
            interests=interests
        )

        print("=" * 60)
        print("TRAVEL PLAN GENERATED")
        print("=" * 60)

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "request": request,
                "answer": result,

                "destination": destination,
                "days": days,
                "people": people,
                "budget": budget,
                "interests": interests
            }
        )

    except Exception as e:

        print("=" * 60)
        print("TRAVEL PLAN ERROR")
        print("=" * 60)

        print("ERROR:", e)

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "request": request,

                "answer": (
                    "Unable to generate the travel plan.\n\n"
                    f"Error: {str(e)}"
                ),

                "destination": destination,
                "days": days,
                "people": people,
                "budget": budget,
                "interests": interests
            }
        )


# =========================================================
# SAVE TRAVEL PLAN
# =========================================================

@app.post("/save-trip")
async def save_trip_route(

    destination: str = Form(...),

    days: int = Form(...),

    people: int = Form(...),

    budget: float = Form(...),

    interests: str = Form(...),

    itinerary: str = Form(...)
):

    trip_id = save_trip(
        destination=destination,
        days=days,
        people=people,
        budget=budget,
        interests=interests,
        itinerary=itinerary
    )

    return RedirectResponse(
        url=f"/trip/{trip_id}",
        status_code=303
    )


# =========================================================
# SAVED TRIPS
# =========================================================

@app.get(
    "/saved-trips",
    response_class=HTMLResponse
)
async def saved_trips(request: Request):

    trips = get_all_trips()

    return templates.TemplateResponse(
        request=request,
        name="saved_trips.html",
        context={
            "request": request,
            "trips": trips
        }
    )


# =========================================================
# VIEW SINGLE TRIP
# =========================================================

@app.get(
    "/trip/{trip_id}",
    response_class=HTMLResponse
)
async def view_trip(
    request: Request,
    trip_id: int
):

    trip = get_trip(trip_id)

    if trip is None:

        return HTMLResponse(
            content="""
            <html>

                <head>
                    <title>Trip Not Found</title>
                </head>

                <body>

                    <div style="
                        text-align:center;
                        margin-top:100px;
                        font-family:Arial;
                    ">

                        <h2>❌ Trip Not Found</h2>

                        <p>
                            The requested travel plan
                            does not exist.
                        </p>

                        <a href="/saved-trips">
                            ← Back to Saved Trips
                        </a>

                    </div>

                </body>

            </html>
            """,

            status_code=404
        )

    return templates.TemplateResponse(
        request=request,
        name="view_trip.html",
        context={
            "request": request,
            "trip": trip
        }
    )


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/health")
async def health_check():

    return {
        "status": "running",
        "application": "Smart Travel Planner",
        "architecture": "Multi-Agent AI",
        "framework": "FastAPI + LangChain",
        "llm": "Hugging Face - Llama 3.1 8B Instruct"
    }