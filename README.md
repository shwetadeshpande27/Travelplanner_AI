# ✈️ AI Travel Planner

An intelligent AI-powered Travel Planner that helps users generate personalized travel plans within a few minutes based on their destination, budget, number of travelers, travel duration, and interests.

## 🚀 Project Overview

AI Travel Planner is a multi-agent AI application designed to simplify travel planning.

Users provide their travel preferences, and multiple AI agents work together to generate a personalized travel itinerary.

## ✨ Features

- **Destination Agent:** Provides destination-related information and suggestions.
- **Weather Agent:** Provides weather information for the selected destination.
- **Budget Agent:** Helps users plan their trips according to their budget.
- **Manager Agent:** Coordinates the different AI agents.
- **Final Planner Agent:** Generates the final personalized travel plan.
- **Save Trips:** Save and view previously generated travel plans.

## 🛠️ Technologies Used

- Python
- LangChain
- Hugging Face
- Ollama
- FastAPI
- HTML
- CSS
- JavaScript
- SQLite

## 📂 Project Structure

```text
Travelplanner_AI/
│
├── agents/
│   ├── budget_agent.py
│   ├── destination_agent.py
│   ├── final_planner_agent.py
│   ├── manager_agent.py
│   └── weather_agent.py
│
├── app/
│   ├── database.py
│   └── main.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   ├── home.html
│   ├── index.html
│   ├── saved_trips.html
│   └── view_trip.html
│
├── tools/
│   ├── budget_tool.py
│   └── weather_tool.py
│
├── test_agents.py
├── test_budget.py
├── test_manager.py
├── test_weather.py
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shwetadeshpande27/Travelplanner_AI.git
```

### 2. Open the project directory

```bash
cd Travelplanner_AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file and add the API credentials required by your project.

Do not upload your API keys or `.env` file to GitHub.

### 7. Run the application

```bash
python -m uvicorn app.main:app --reload
```

Open your browser:

```text
http://127.0.0.1:8000
```

## 🎯 How It Works

1. User enters the destination.
2. User selects the number of travel days and people.
3. User enters their budget and interests.
4. The Manager Agent coordinates multiple specialized agents.
5. Agents collect and process relevant travel information.
6. The Final Planner Agent generates a personalized travel itinerary.
7. Users can save and view their travel plans.

## 👩‍💻 Developer

**Shweta Deshpande**

B.Tech Information Technology

GitHub: [@shwetadeshpande27](https://github.com/shwetadeshpande27)

## 📌 Future Enhancements

- Hotel recommendations.
- Interactive maps and routes.
- More personalized travel recommendations.
- Improved travel cost estimation.
- Multilingual support.

---

⭐ If you find this project useful, consider giving it a star!
