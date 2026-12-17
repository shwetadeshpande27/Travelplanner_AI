from tools.weather_tool import get_weather


# --------------------------------------------------
# WEATHER AGENT
# --------------------------------------------------

def weather_agent(destination):
    """
    Weather Agent

    Gets real weather information from the
    weather API through the Weather Tool.

    No LLM call is required here.
    """

    weather_data = get_weather(destination)

    return weather_data