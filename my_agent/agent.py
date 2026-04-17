from google.adk.agents.llm_agent import Agent
from datetime import datetime
import pytz

country_map = {
    "india": "IN",
    "usa": "US",
    "united states": "US",
    "uk": "GB",
    "united kingdom": "GB",
    "japan": "JP",
    "australia": "AU"
}

def get_current_time(country: str):
    try:
        code = country_map.get(country.lower())

        if not code:
            return {"status": "error", "message": "Country not supported"}

        timezone = pytz.country_timezones[code][0]
        current_time = datetime.now(pytz.timezone(timezone))

        return {
            "status": "success",
            "country": country,
            "current_time": current_time.strftime("%Y-%m-%d %H:%M:%S")
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}
    

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description="Tells the current time in a specified country.",
    instruction="""
    You are a helpful assistant that provides the current time for a given country.

    When the user asks for the current time in any country:
    - ALWAYS call the tool `get_current_time`
    - Extract the country name correctly
    - Return ONLY the formatted time from the tool response
    - Do not make up the time yourself

    Example:
    User: What is the time in India?
    → Call tool with country="India"
    """,
    tools=[get_current_time],
)
